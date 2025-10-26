"""
FastAPI backend for Portfolio AI application.
"""
import os
import uuid
import magic
import re
from datetime import datetime
from pathlib import Path
from dotenv import load_dotenv
from fastapi import FastAPI, File, UploadFile, Form, HTTPException, Request, Body
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from services.supabase_service import get_supabase_service
from services.resume_parser import parse_resume
from services.ai_service import get_ai_service
from services.portfolio_template import generate_html, create_portfolio_zip
from services.interview_service import get_interview_service

# Load environment variables from root .env file
env_path = Path(__file__).parent.parent / ".env"
load_dotenv(dotenv_path=env_path)

# Initialize rate limiter
limiter = Limiter(key_func=get_remote_address)

app = FastAPI(
    title="Portfolio AI API",
    description="Backend API for AI-powered portfolio generation, interview simulation, and resume optimization",
    version="0.1.0"
)

# Add rate limiter state to app
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001", "http://localhost:3002"],  # Frontend URLs
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# In-memory session storage for interview sessions (MVP - not persisted)
# Note: Sessions will be lost on server restart (expected MVP behavior)
interview_sessions = {}


@app.get("/")
async def root():
    """Root endpoint."""
    return {"message": "Portfolio AI API is running"}


@app.get("/api/health")
async def health_check():
    """Health check endpoint with timestamp."""
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat()
    }


@app.post("/api/test-storage-upload")
async def test_storage_upload():
    """
    Test endpoint to verify Supabase Storage upload functionality.
    Uploads a small test file to the resume-uploads bucket.
    """
    try:
        supabase_service = get_supabase_service()

        # Create a small test file
        test_content = b"Test file content for Supabase Storage validation"
        test_filename = f"test_{datetime.utcnow().strftime('%Y%m%d_%H%M%S')}.txt"

        # Upload to resume-uploads bucket
        result = supabase_service.upload_file(
            bucket_name="resume-uploads",
            file_path=f"tests/{test_filename}",
            file_data=test_content,
            content_type="text/plain"
        )

        if result.get("success"):
            return {
                "status": "success",
                "message": "File uploaded successfully to Supabase Storage",
                "file_path": result.get("path"),
                "url": result.get("url")
            }
        else:
            return {
                "status": "error",
                "message": result.get("error")
            }

    except Exception as e:
        return {
            "status": "error",
            "message": f"Storage upload failed: {str(e)}"
        }


# File validation constants
MAX_FILE_SIZE = 5 * 1024 * 1024  # 5MB in bytes
ALLOWED_MIME_TYPES = {
    "application/pdf",
    "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
}
ALLOWED_EXTENSIONS = {".pdf", ".docx"}


def sanitize_filename(filename: str) -> str:
    """
    Sanitize filename to prevent path traversal and log injection.

    Args:
        filename: Original filename from upload

    Returns:
        Sanitized filename (alphanumeric, dots, hyphens, underscores only)
    """
    # Keep only safe characters: alphanumeric, dots, hyphens, underscores
    sanitized = re.sub(r'[^a-zA-Z0-9._-]', '_', filename)
    # Remove leading/trailing dots and spaces
    sanitized = sanitized.strip('. ')
    # Limit length
    if len(sanitized) > 255:
        sanitized = sanitized[:255]
    return sanitized if sanitized else "unnamed_file"


@app.post("/api/portfolio/generate")
@limiter.limit("10/minute")
async def generate_portfolio(
    request: Request,
    file: UploadFile = File(...),
    template_style: str = Form(...)
):
    """
    Generate portfolio from uploaded resume.

    Rate limit: 10 requests per minute per IP address.

    Args:
        request: FastAPI request object (for rate limiting)
        file: Resume file (PDF or DOCX, max 5MB)
        template_style: Template style ('minimal' or 'modern')

    Returns:
        JSON response with portfolio data and IDs
    """
    # Track uploaded file path for cleanup on failure
    uploaded_file_path = None
    resume_id = None

    try:
        # Validate template_style
        if template_style not in ["minimal", "modern"]:
            raise HTTPException(
                status_code=400,
                detail="Invalid template_style. Must be 'minimal' or 'modern'"
            )

        # Validate file exists
        if not file:
            raise HTTPException(
                status_code=400,
                detail="No file provided"
            )

        # Read file content
        file_content = await file.read()
        file_size = len(file_content)

        # Validate file size
        if file_size > MAX_FILE_SIZE:
            raise HTTPException(
                status_code=413,
                detail=f"File too large. Maximum size is {MAX_FILE_SIZE / 1024 / 1024}MB"
            )

        # Validate file extension
        file_extension = Path(file.filename).suffix.lower()
        if file_extension not in ALLOWED_EXTENSIONS:
            raise HTTPException(
                status_code=400,
                detail=f"Invalid file type. Allowed types: {', '.join(ALLOWED_EXTENSIONS)}"
            )

        # Validate MIME type using magic bytes
        mime_type = magic.from_buffer(file_content, mime=True)

        # Special handling for DOCX: python-magic on Windows may detect as application/octet-stream
        # Check for DOCX file signature (PK header for ZIP-based Office formats)
        is_valid_docx = (
            file_extension == ".docx" and
            (mime_type == "application/vnd.openxmlformats-officedocument.wordprocessingml.document" or
             (mime_type == "application/octet-stream" and file_content[:2] == b'PK') or
             mime_type == "application/zip")
        )

        is_valid_pdf = file_extension == ".pdf" and mime_type == "application/pdf"

        if not (is_valid_pdf or is_valid_docx):
            raise HTTPException(
                status_code=400,
                detail=f"Invalid file type. File appears to be {mime_type}. Only PDF and DOCX files are allowed."
            )

        # Generate unique filename
        unique_filename = f"{uuid.uuid4()}{file_extension}"

        # Get Supabase service
        supabase_service = get_supabase_service()

        # Upload file to Supabase Storage
        upload_result = supabase_service.upload_file(
            bucket_name="resume-uploads",
            file_path=unique_filename,
            file_data=file_content,
            content_type=mime_type
        )

        if not upload_result.get("success"):
            raise HTTPException(
                status_code=500,
                detail=f"Failed to upload file: {upload_result.get('error')}"
            )

        # Store uploaded file path for potential cleanup
        uploaded_file_path = unique_filename

        # Insert resume metadata with sanitized filename
        sanitized_name = sanitize_filename(file.filename)
        metadata_result = supabase_service.insert_resume_metadata(
            filename=sanitized_name,
            file_size=file_size
        )

        if not metadata_result.get("success"):
            # Cleanup uploaded file on metadata failure
            supabase_service.delete_file("resume-uploads", uploaded_file_path)
            raise HTTPException(
                status_code=500,
                detail=f"Failed to save resume metadata: {metadata_result.get('error')}"
            )

        resume_id = metadata_result["resume_id"]

        # Save file temporarily for parsing
        temp_file_path = Path(__file__).parent / "temp" / unique_filename
        temp_file_path.parent.mkdir(exist_ok=True)

        try:
            with open(temp_file_path, "wb") as f:
                f.write(file_content)

            # Parse resume
            resume_data = parse_resume(str(temp_file_path))

        except Exception as e:
            # Clean up temp file and uploaded file on parse failure
            if temp_file_path.exists():
                try:
                    temp_file_path.unlink()
                except Exception:
                    pass  # Best effort cleanup
            # Cleanup uploaded file from storage
            if uploaded_file_path:
                supabase_service.delete_file("resume-uploads", uploaded_file_path)
            raise HTTPException(
                status_code=400,
                detail=f"Failed to parse resume: {str(e)}"
            )
        finally:
            # Clean up temp file after parsing
            if temp_file_path.exists():
                try:
                    temp_file_path.unlink()
                except Exception:
                    pass  # Best effort cleanup

        # Generate portfolio using Claude AI
        try:
            ai_service = get_ai_service()
            ai_result = ai_service.generate_portfolio_content(resume_data)

            if not ai_result.get("success"):
                # Cleanup on AI failure
                if uploaded_file_path:
                    supabase_service.delete_file("resume-uploads", uploaded_file_path)
                raise HTTPException(
                    status_code=500,
                    detail=f"Failed to generate portfolio: {ai_result.get('error')}"
                )

            portfolio_content = ai_result["portfolio"]
        except HTTPException:
            raise
        except Exception as e:
            # Cleanup on unexpected AI failure
            if uploaded_file_path:
                supabase_service.delete_file("resume-uploads", uploaded_file_path)
            raise HTTPException(
                status_code=500,
                detail=f"Failed to generate portfolio: {str(e)}"
            )

        # Save portfolio to database
        portfolio_result = supabase_service.insert_portfolio(
            resume_id=resume_id,
            template_style=template_style,
            portfolio_data=portfolio_content
        )

        if not portfolio_result.get("success"):
            # Cleanup on portfolio save failure - this is the critical transactional cleanup
            if uploaded_file_path:
                supabase_service.delete_file("resume-uploads", uploaded_file_path)
            raise HTTPException(
                status_code=500,
                detail=f"Failed to save portfolio: {portfolio_result.get('error')}"
            )

        portfolio_id = portfolio_result["portfolio_id"]

        # Return success response
        return {
            "success": True,
            "portfolio": portfolio_content,
            "portfolio_id": portfolio_id,
            "resume_id": resume_id
        }

    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        # Catch any unexpected errors
        raise HTTPException(
            status_code=500,
            detail=f"Unexpected error: {str(e)}"
        )


@app.get("/api/portfolio/download/{portfolio_id}")
async def download_portfolio(portfolio_id: str):
    """
    Download portfolio as ZIP file.

    Args:
        portfolio_id: UUID of the portfolio to download

    Returns:
        StreamingResponse with ZIP file containing index.html

    Raises:
        HTTPException: 400 if invalid UUID, 404 if portfolio not found, 500 for other errors
    """
    try:
        # Validate UUID format
        import uuid
        try:
            uuid.UUID(portfolio_id)
        except ValueError:
            raise HTTPException(
                status_code=400,
                detail="Invalid portfolio_id format. Must be a valid UUID."
            )

        # Get Supabase service
        supabase_service = get_supabase_service()

        # Retrieve portfolio from database
        portfolio_result = supabase_service.get_portfolio(portfolio_id)

        if not portfolio_result.get("success"):
            raise HTTPException(
                status_code=404,
                detail=f"Portfolio not found: {portfolio_result.get('error')}"
            )

        portfolio = portfolio_result["portfolio"]
        portfolio_data = portfolio["portfolio_data"]
        template_style = portfolio["template_style"]

        # Generate HTML from template
        try:
            html_content = generate_html(portfolio_data, template_style)
        except ValueError as e:
            raise HTTPException(
                status_code=500,
                detail=f"Failed to generate HTML: {str(e)}"
            )

        # Create ZIP file
        zip_buffer = create_portfolio_zip(html_content, filename="portfolio")

        # Increment download count
        supabase_service.increment_download_count(portfolio_id)

        # Return ZIP file as streaming response
        return StreamingResponse(
            zip_buffer,
            media_type="application/zip",
            headers={
                "Content-Disposition": f"attachment; filename=portfolio-{portfolio_id[:8]}.zip"
            }
        )

    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        # Catch any unexpected errors
        import traceback
        error_trace = traceback.format_exc()
        print(f"ERROR in download_portfolio: {error_trace}")
        raise HTTPException(
            status_code=500,
            detail=f"Failed to generate download: {str(e)}"
        )


# ===== Interview API Endpoints =====

# Pydantic models for request/response validation
class StartInterviewRequest(BaseModel):
    """Request model for starting an interview session."""
    role: str = Field(..., description="Job role (e.g., 'Software Engineer')")
    industry: str = Field(..., description="Industry (e.g., 'Tech', 'Finance')")
    num_questions: int = Field(default=5, ge=5, le=10, description="Number of questions to generate (5-10)")


class QuestionResponse(BaseModel):
    """Model for a single interview question."""
    id: int = Field(..., description="Question ID")
    question: str = Field(..., description="Question text")
    category: str = Field(..., description="Question category: behavioral, technical, or situational")


class StartInterviewResponse(BaseModel):
    """Response model for starting an interview session."""
    session_id: str = Field(..., description="Unique session identifier")
    questions: List[QuestionResponse] = Field(..., description="List of interview questions")
    current_question_index: int = Field(..., description="Current question index (0-based)")


class SubmitAnswerRequest(BaseModel):
    """Request model for submitting an interview answer."""
    session_id: str = Field(..., description="Session identifier")
    question_id: int = Field(..., description="Question ID being answered")
    answer: str = Field(..., description="Candidate's answer")


class FeedbackResponse(BaseModel):
    """Model for answer feedback."""
    strengths: List[str] = Field(..., description="What the candidate did well")
    improvements: List[str] = Field(..., description="Areas for improvement")
    score: int = Field(..., ge=0, le=10, description="Score from 0-10")
    revised_example: str = Field(..., description="Improved version of the answer")


class SubmitAnswerResponse(BaseModel):
    """Response model for submitting an interview answer."""
    feedback: FeedbackResponse = Field(..., description="Evaluation feedback")
    next_question: Optional[QuestionResponse] = Field(None, description="Next question or null if complete")
    is_complete: bool = Field(..., description="Whether the interview is complete")


class InterviewDetailResponse(BaseModel):
    """Model for a single question's full detail in summary."""
    question: str = Field(..., description="Question text")
    answer: str = Field(..., description="Candidate's answer")
    feedback: FeedbackResponse = Field(..., description="Evaluation feedback")
    score: int = Field(..., description="Score for this answer")


class InterviewSummaryResponse(BaseModel):
    """Response model for interview summary."""
    overall_score: float = Field(..., description="Average score across all answers")
    strengths: List[str] = Field(..., description="Top strengths identified")
    improvements: List[str] = Field(..., description="Top areas for improvement")
    details: List[InterviewDetailResponse] = Field(..., description="Detailed breakdown of each Q&A")


@app.post("/api/interview/start", response_model=StartInterviewResponse)
async def start_interview(request: StartInterviewRequest = Body(...)):
    """
    Start a new interview session.

    Generates interview questions based on role and industry, creates a session,
    and returns session_id with questions.

    Args:
        request: StartInterviewRequest with role, industry, and num_questions

    Returns:
        StartInterviewResponse with session_id, questions, and current_question_index

    Raises:
        HTTPException: 400 for invalid parameters, 500 for generation errors
    """
    try:
        # Validate input parameters
        if not request.role or not request.role.strip():
            raise HTTPException(
                status_code=400,
                detail="Role is required and cannot be empty"
            )

        if not request.industry or not request.industry.strip():
            raise HTTPException(
                status_code=400,
                detail="Industry is required and cannot be empty"
            )

        # Get interview service and generate questions
        interview_service = get_interview_service()
        result = interview_service.generate_questions(
            role=request.role,
            industry=request.industry,
            num_questions=request.num_questions
        )

        if not result.get("success"):
            raise HTTPException(
                status_code=500,
                detail=f"Failed to generate questions: {result.get('error', 'Unknown error')}"
            )

        questions = result["questions"]

        # Generate unique session ID
        session_id = str(uuid.uuid4())

        # Create session object
        session = {
            "session_id": session_id,
            "role": request.role,
            "industry": request.industry,
            "questions": questions,
            "answers": [],
            "current_index": 0,
            "created_at": datetime.utcnow().isoformat(),
            "is_complete": False
        }

        # Store session in memory
        interview_sessions[session_id] = session

        # Return response
        return StartInterviewResponse(
            session_id=session_id,
            questions=[QuestionResponse(**q) for q in questions],
            current_question_index=0
        )

    except HTTPException:
        raise
    except Exception as e:
        print(f"[ERROR] Failed to start interview: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Failed to start interview: {str(e)}"
        )


@app.post("/api/interview/answer", response_model=SubmitAnswerResponse)
async def submit_answer(request: SubmitAnswerRequest = Body(...)):
    """
    Submit an answer to an interview question.

    Evaluates the answer, stores feedback, and returns next question if available.

    Args:
        request: SubmitAnswerRequest with session_id, question_id, and answer

    Returns:
        SubmitAnswerResponse with feedback, next_question, and is_complete flag

    Raises:
        HTTPException: 400 for invalid parameters, 404 for session not found, 500 for evaluation errors
    """
    try:
        # Validate session_id exists
        if request.session_id not in interview_sessions:
            raise HTTPException(
                status_code=404,
                detail=f"Session not found: {request.session_id}"
            )

        # Retrieve session
        session = interview_sessions[request.session_id]

        # Validate answer is non-empty
        if not request.answer or not request.answer.strip():
            raise HTTPException(
                status_code=400,
                detail="Answer cannot be empty"
            )

        # Find the question being answered
        question_obj = next(
            (q for q in session["questions"] if q["id"] == request.question_id),
            None
        )

        if not question_obj:
            raise HTTPException(
                status_code=400,
                detail=f"Question ID {request.question_id} not found in session"
            )

        # Evaluate answer using interview service
        interview_service = get_interview_service()
        eval_result = interview_service.evaluate_answer(
            question=question_obj["question"],
            user_answer=request.answer,
            role=session["role"]
        )

        if not eval_result.get("success"):
            raise HTTPException(
                status_code=500,
                detail=f"Failed to evaluate answer: {eval_result.get('error', 'Unknown error')}"
            )

        evaluation = eval_result["evaluation"]

        # Store answer and feedback in session
        answer_record = {
            "question_id": request.question_id,
            "question": question_obj["question"],
            "answer": request.answer,
            "feedback": evaluation,
            "timestamp": datetime.utcnow().isoformat()
        }
        session["answers"].append(answer_record)

        # Increment current_question_index
        session["current_index"] += 1

        # Determine if interview is complete
        is_complete = session["current_index"] >= len(session["questions"])
        session["is_complete"] = is_complete

        # Get next question if not complete
        next_question = None
        if not is_complete:
            next_q = session["questions"][session["current_index"]]
            next_question = QuestionResponse(**next_q)

        # Return response
        return SubmitAnswerResponse(
            feedback=FeedbackResponse(**evaluation),
            next_question=next_question,
            is_complete=is_complete
        )

    except HTTPException:
        raise
    except Exception as e:
        print(f"[ERROR] Failed to submit answer: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Failed to submit answer: {str(e)}"
        )


@app.get("/api/interview/summary/{session_id}", response_model=InterviewSummaryResponse)
async def get_interview_summary(session_id: str):
    """
    Get complete interview performance summary.

    Aggregates all answers and feedback, calculates overall score, identifies
    top strengths and improvements.

    Args:
        session_id: Session identifier

    Returns:
        InterviewSummaryResponse with overall_score, strengths, improvements, and details

    Raises:
        HTTPException: 404 for session not found
    """
    try:
        # Validate session_id exists
        if session_id not in interview_sessions:
            raise HTTPException(
                status_code=404,
                detail=f"Session not found: {session_id}"
            )

        # Retrieve session
        session = interview_sessions[session_id]

        # If no answers yet, return empty summary
        if not session["answers"]:
            return InterviewSummaryResponse(
                overall_score=0.0,
                strengths=[],
                improvements=[],
                details=[]
            )

        # Calculate average score
        total_score = sum(ans["feedback"]["score"] for ans in session["answers"])
        overall_score = total_score / len(session["answers"])

        # Aggregate strengths (count frequency)
        all_strengths = []
        for ans in session["answers"]:
            all_strengths.extend(ans["feedback"]["strengths"])

        # Get top 3-5 most common strengths (or unique if less)
        from collections import Counter
        strength_counts = Counter(all_strengths)
        top_strengths = [strength for strength, _ in strength_counts.most_common(5)]

        # Aggregate improvements (count frequency)
        all_improvements = []
        for ans in session["answers"]:
            all_improvements.extend(ans["feedback"]["improvements"])

        # Get top 3-5 most common improvements
        improvement_counts = Counter(all_improvements)
        top_improvements = [improvement for improvement, _ in improvement_counts.most_common(5)]

        # Build detailed breakdown
        details = []
        for ans in session["answers"]:
            details.append(
                InterviewDetailResponse(
                    question=ans["question"],
                    answer=ans["answer"],
                    feedback=FeedbackResponse(**ans["feedback"]),
                    score=ans["feedback"]["score"]
                )
            )

        # Return summary
        return InterviewSummaryResponse(
            overall_score=round(overall_score, 1),
            strengths=top_strengths,
            improvements=top_improvements,
            details=details
        )

    except HTTPException:
        raise
    except Exception as e:
        print(f"[ERROR] Failed to get interview summary: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Failed to get interview summary: {str(e)}"
        )
