# Epic 3: Resume Optimizer & Polish

**Goal:** Deliver the Resume Optimizer feature that analyzes resumes against job descriptions and provides actionable ATS-compatible improvement suggestions. Complete the hackathon submission with comprehensive error handling, loading states, documentation, and Loom demo recording.

**Time Allocation:** Hours 4.5-6 (90 minutes total)

---

## Story 3.1: Create Resume Analysis Service

**As a** developer,
**I want** a service that analyzes resumes for ATS compatibility and improvement opportunities,
**so that** job seekers receive specific, actionable feedback on their resume quality.

### Acceptance Criteria

1. Analysis service created at `/backend/services/resume_analyzer.py` with function `analyze_resume(resume_data: dict, job_description: str = None) -> dict`
2. Claude AI prompt engineered to evaluate resumes across multiple dimensions: ATS keyword optimization, action verbs, quantifiable achievements, formatting issues, clarity, impact
3. If job description provided, analysis includes keyword gap analysis comparing resume to job requirements
4. Service returns structured feedback: `{"overall_score": 0-100, "ats_score": 0-100, "suggestions": [{"category": "...", "priority": "high|medium|low", "issue": "...", "recommendation": "...", "example": "..."}]}`
5. Suggestions prioritized with top 5-10 most impactful improvements listed first
6. Each suggestion includes before/after example demonstrating the improvement
7. Service categorizes suggestions: "ATS Keywords", "Action Verbs", "Quantification", "Formatting", "Clarity", "Impact"
8. Analysis completes within 10 seconds for typical resume
9. Manual test with 3 resumes (strong, average, weak) confirms varied, relevant feedback

---

## Story 3.2: Build Resume Optimizer Backend API Endpoint

**As a** frontend developer,
**I want** a REST API endpoint that accepts resume uploads with optional job descriptions and returns optimization analysis,
**so that** the frontend can display actionable improvement suggestions to users.

### Acceptance Criteria

1. POST endpoint created at `/api/resume/optimize` accepting multipart/form-data with resume file and optional job_description text field
2. Endpoint validates file type (PDF or DOCX) and size (max 5MB) before processing
3. Resume parsing service reused from Epic 1 to extract structured data
4. Analysis service called with parsed resume data and optional job description
5. Response format: `{"success": true, "analysis": {...}, "resume_id": "uuid"}`
6. Error responses include appropriate status codes and user-friendly messages
7. Endpoint reuses existing file upload and validation logic from Portfolio Builder (DRY principle)
8. FastAPI Swagger docs updated with endpoint specification
9. Manual test via Postman confirms end-to-end analysis flow with and without job description

---

## Story 3.3: Build Resume Optimizer Frontend UI

**As a** job seeker,
**I want** an interface to upload my resume and optionally paste a job description to receive improvement suggestions,
**so that** I can optimize my resume for ATS systems and specific job applications.

### Acceptance Criteria

1. Resume Optimizer page created at `/frontend/app/optimizer/page.tsx` with two-column layout
2. Left column contains file upload area (reusing react-dropzone component from Portfolio Builder)
3. Right column contains optional job description textarea with placeholder: "Paste job description here for targeted analysis (optional)"
4. "Analyze Resume" button triggers file upload and analysis request to backend
5. Loading state displays during analysis with spinner and text "Analyzing your resume..."
6. Results view displays overall score with visual progress bar or score badge
7. Suggestions organized by category with expandable sections (Accordion or tabs UI)
8. Each suggestion displays: priority badge (high/medium/low), issue description, recommendation, before/after example
9. High-priority suggestions highlighted visually (red/orange border or icon)
10. "Download Report" button (optional) exports analysis as PDF
11. Error states handle common failures: file upload errors, parsing failures, API errors with user-friendly messages

---

## Story 3.4: Add Resume Optimizer to Landing Page Navigation

**As a** job seeker,
**I want** to access the Resume Optimizer feature from the landing page,
**so that** I can easily discover and use this feature.

### Acceptance Criteria

1. Resume Optimizer feature card on Landing Page updated to remove "coming soon" badge
2. Feature card includes icon (checkmark or magnifying glass), title, 1-sentence description emphasizing ATS optimization
3. "Try It Now" button links to `/optimizer` page
4. Navigation header updated to include "Resume Optimizer" link
5. All three features (Portfolio Builder, Mock Interviewer, Resume Optimizer) now accessible from landing page
6. No broken links or console errors after navigation changes
7. Landing page fully responsive on desktop, tablet, mobile viewports

---

## Story 3.5: Implement Comprehensive Error Handling and Loading States

**As a** job seeker,
**I want** clear feedback when something goes wrong or while operations are processing,
**so that** I understand system status and can take appropriate recovery actions.

### Acceptance Criteria

1. Global error boundary component created in Next.js to catch React rendering errors
2. All backend API endpoints return consistent error format: `{"success": false, "error": "message", "code": "ERROR_CODE"}`
3. Frontend displays user-friendly error messages for common scenarios:
   - File upload failures: "Unable to upload file. Please check your internet connection."
   - File too large: "File exceeds 5MB limit. Please use a smaller file."
   - Unsupported format: "Please upload PDF or DOCX files only."
   - Parsing failures: "Unable to read resume. Try uploading a different format."
   - API unavailable: "Service temporarily unavailable. Please try again in a moment."
4. All AI processing operations display loading indicators with meaningful text (not just generic "Loading...")
5. Loading states include estimated time where appropriate: "Generating portfolio (typically 20-30 seconds)..."
6. Network request failures implement automatic retry (1 retry with 2-second delay) before showing error
7. Toast notifications or alert components display success messages after operations complete
8. All forms include client-side validation with inline error messages
9. Console errors eliminated in production build (warnings acceptable)

---

## Story 3.6: Add Rate Limiting and Security Hardening

**As a** platform operator,
**I want** basic rate limiting and security measures in place,
**so that** the application is protected from abuse and common vulnerabilities.

### Acceptance Criteria

1. FastAPI rate limiting middleware implemented: 100 requests per hour per IP address
2. Rate limit exceeded returns 429 status with message: "Too many requests. Please try again later."
3. File upload endpoints enforce strict type validation using python-magic (not just extension checking)
4. File size limits enforced at both frontend (client-side check) and backend (server-side validation)
5. All user inputs sanitized to prevent XSS attacks (HTML escaping in frontend rendering)
6. Environment variables validated at application startup; server refuses to start if required keys missing
7. Supabase Storage bucket configured with private access; files only accessible via signed URLs
8. CORS middleware allows only specified origins (no wildcard `*` in production)
9. API endpoints reject requests with malformed JSON or missing required fields with clear error messages
10. Basic request logging implemented: timestamp, endpoint, status code, IP address (stored to console for hackathon, file for production)

---

## Story 3.7: Create Comprehensive Documentation and README

**As a** developer or judge evaluating the project,
**I want** clear documentation explaining how to set up and run the application,
**so that** I can reproduce the demo environment on my own machine within 15 minutes.

### Acceptance Criteria

1. Root `README.md` updated with complete setup instructions including prerequisites (Python 3.10+, Node.js 18+)
2. README includes step-by-step setup: clone repo, install backend dependencies, install frontend dependencies, configure environment variables
3. `.env.example` file documented with descriptions for each variable and where to obtain API keys
4. README includes commands to run both services: `cd backend && uvicorn main:app --reload` and `cd frontend && npm run dev`
5. README documents all available features with screenshots or descriptions
6. API documentation accessible at `http://localhost:8000/docs` with Swagger UI
7. Code includes inline comments for complex logic (resume parsing edge cases, AI prompt engineering rationale)
8. Each service directory includes its own README with architectural decisions and file structure
9. Test data directory (`/backend/test-data/`) includes 3 sample resumes for manual testing
10. README includes troubleshooting section for common issues: CORS errors, API key problems, dependency conflicts

---

## Story 3.8: Final Polish and Loom Demo Recording

**As a** hackathon participant,
**I want** a polished, bug-free demo that showcases all three features,
**so that** I can submit a compelling Loom video demonstrating the platform's value.

### Acceptance Criteria

1. All three features (Portfolio Builder, Mock Interviewer, Resume Optimizer) tested end-to-end with zero critical bugs
2. UI polish applied: consistent spacing, typography, color scheme across all pages
3. Landing page includes compelling hero copy and clear value proposition
4. All loading states, error states, and success states display appropriate messages
5. Browser console has zero errors during normal operation (warnings acceptable)
6. Mobile responsive layouts tested on at least one tablet and mobile viewport size
7. Loom demo video recorded (5-8 minutes) demonstrating:
   - Landing page introduction
   - Portfolio Builder: upload resume → select template → download ZIP → show working portfolio in browser
   - Mock Interviewer: select role → answer 2-3 questions → receive feedback → view summary
   - Resume Optimizer: upload resume + job description → view analysis → show improvement suggestions
8. Git repository cleaned: no unnecessary files, `.env` not committed, clear commit history
9. Final commit tagged as `v1.0-hackathon-submission`
10. Loom video link and GitHub repository URL ready for submission

---
