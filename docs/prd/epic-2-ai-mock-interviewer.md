# Epic 2: AI Mock Interviewer

**Goal:** Build a conversational AI Mock Interviewer that allows job seekers to practice interviews with role-specific questions, receive real-time feedback on their answers, and get a comprehensive performance summary. This epic delivers a unique differentiating feature that competitors lack.

**Time Allocation:** Hours 3-4.5 (90 minutes total)

---

## Story 2.1: Create Interview Question Generation Service

**As a** developer,
**I want** a service that generates role-specific interview questions using Claude AI,
**so that** the Mock Interviewer can provide relevant, tailored questions for different job roles.

### Acceptance Criteria

1. Interview service created at `/backend/services/interview_service.py` with function `generate_questions(role: str, industry: str, num_questions: int) -> list`
2. Claude AI prompt engineered to generate realistic interview questions for specified role (e.g., "Software Engineer", "Marketing Manager", "Data Analyst")
3. Service returns list of 5-7 questions with structure: `[{"id": 1, "question": "...", "category": "behavioral|technical|situational"}]`
4. Questions include mix of behavioral (STAR method), technical (role-specific skills), and situational (problem-solving) types
5. Service validates Claude API response ensures minimum 5 questions returned
6. Error handling returns structured error if AI generation fails: `{"success": false, "error": "Question generation failed"}`
7. Manual test with 3 different roles (e.g., "Software Engineer", "Sales Representative", "Product Manager") confirms diverse, relevant questions
8. Question generation completes within 10 seconds for typical request

---

## Story 2.2: Build Interview Response Evaluation Service

**As a** developer,
**I want** a service that analyzes user interview answers and provides constructive feedback,
**so that** job seekers receive actionable guidance on improving their responses.

### Acceptance Criteria

1. Evaluation function added to `/backend/services/interview_service.py`: `evaluate_answer(question: str, user_answer: str, role: str) -> dict`
2. Claude AI prompt engineered to analyze answer quality considering: relevance, structure (STAR format for behavioral), specificity, clarity, confidence indicators
3. Service returns feedback with structure: `{"strengths": ["..."], "improvements": ["..."], "score": 0-10, "revised_example": "..."}`
4. Feedback is constructive and encouraging, avoiding harsh criticism while providing specific improvement suggestions
5. Service handles edge cases: very short answers (<20 words), off-topic responses, "I don't know" answers with appropriate feedback
6. Manual test with 5 sample question/answer pairs confirms useful, varied feedback
7. Evaluation completes within 5 seconds per answer
8. Service includes optional caching for development to preserve API quota

---

## Story 2.3: Create Mock Interviewer Backend API Endpoints

**As a** frontend developer,
**I want** REST API endpoints to start interviews, submit answers, and retrieve feedback,
**so that** the frontend can orchestrate the interview conversation flow.

### Acceptance Criteria

1. POST endpoint created at `/api/interview/start` accepting `{"role": "...", "industry": "..."}` and returning session ID + initial questions
2. Endpoint creates interview session with unique ID, stores in-memory or database with questions list
3. Response format: `{"session_id": "uuid", "questions": [{"id": 1, "question": "..."}], "current_question_index": 0}`
4. POST endpoint created at `/api/interview/answer` accepting `{"session_id": "...", "question_id": 1, "answer": "..."}`
5. Answer endpoint calls evaluation service, stores answer and feedback in session
6. Answer endpoint returns: `{"feedback": {...}, "next_question": {...} or null, "is_complete": false}`
7. GET endpoint created at `/api/interview/summary/{session_id}` returning complete performance summary
8. Summary endpoint aggregates all answers and feedback, uses Claude to generate overall assessment
9. Error handling for invalid session IDs, missing parameters returns appropriate 400/404 status codes
10. FastAPI Swagger docs updated with all interview endpoints and example payloads

---

## Story 2.4: Build Mock Interviewer Chat Interface

**As a** job seeker,
**I want** a conversational chat interface to practice interviews,
**so that** I can answer questions in a realistic, interactive environment.

### Acceptance Criteria

1. Mock Interviewer page created at `/frontend/app/interview/page.tsx` with clean layout
2. Role/industry selection form displays at start with dropdown menus (minimum 5 roles: Software Engineer, Marketing Manager, Sales Rep, Data Analyst, Product Manager)
3. "Start Interview" button calls backend `/api/interview/start` and initializes chat interface
4. Chat interface displays messages in conversation format: AI questions on left, user answers on right
5. Current question displayed prominently with text input area for user answer
6. "Submit Answer" button sends answer to backend and displays loading state while waiting for feedback
7. Feedback displayed in chat as AI message after each answer with expandable sections for strengths/improvements
8. Chat auto-scrolls to latest message after each interaction
9. "Next Question" button appears after feedback, advancing to next question
10. Question counter displays progress: "Question 3 of 7"

---

## Story 2.5: Implement Interview Performance Summary

**As a** job seeker,
**I want** a comprehensive summary of my interview performance,
**so that** I can understand my overall strengths and areas for improvement.

### Acceptance Criteria

1. Upon completing final question, interview session marked as complete
2. Frontend calls `/api/interview/summary/{session_id}` endpoint automatically
3. Summary view displays overall performance score (average of individual question scores)
4. Summary includes aggregated strengths section listing top 3-5 consistent strengths across answers
5. Summary includes development areas section with top 3-5 improvement recommendations
6. Summary displays question-by-question breakdown with user's answer, feedback, and score
7. "Retake Interview" button allows user to start new interview session with same or different role
8. "Download Report" button (optional) exports summary as PDF using @react-pdf/renderer
9. Summary page accessible from interview completion or via direct link with session ID
10. Summary data persists for session duration (in-memory storage acceptable for hackathon)

---

## Story 2.6: Add Mock Interviewer to Landing Page Navigation

**As a** job seeker,
**I want** to access the Mock Interviewer feature from the landing page,
**so that** I can easily discover and use this feature.

### Acceptance Criteria

1. Mock Interviewer feature card on Landing Page updated to remove "coming soon" badge
2. Feature card includes icon (chat bubble or microphone), title, 1-sentence description
3. "Try It Now" button links to `/interview` page
4. Feature card highlighted as "unique differentiator" or "only available here" with visual indicator
5. Navigation header updated to include "Mock Interviewer" link
6. Landing page feature cards reordered to prioritize Mock Interviewer as second feature (after Portfolio Builder)
7. No broken links or console errors after navigation changes

---
