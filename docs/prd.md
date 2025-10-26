# AI Career Acceleration Platform Product Requirements Document (PRD)

**Version:** v1.0
**Date:** October 26, 2025
**Status:** Ready for Architecture Review

---

## Goals and Background Context

### Goals

- Deliver a working 6-hour hackathon demo with 3 core features (Portfolio Builder, AI Mock Interviewer, Resume Optimizer)
- Validate the free-tier API sustainability model with zero costs during development (<$5 total spend)
- Demonstrate unique differentiation through AI-first career tools that competitors lack
- Prove end-to-end technical feasibility of FastAPI + Next.js + Supabase + Claude architecture
- Enable job seekers to generate professional portfolios, practice interviews, and optimize resumes in under 30 minutes
- Establish foundation for post-hackathon expansion to all 7 planned features within 4 weeks
- Gather actionable user feedback from 5-10 test users during hackathon demo phase

### Background Context

The AI Career Acceleration Platform addresses the critical gap between expensive traditional career services ($100-500 for resumes, $75-300/hour for coaching) and fragmented AI tools that require technical knowledge. Job seekers, career changers, and recent graduates struggle to create compelling professional materials, prepare effectively for interviews, and discover relevant opportunities efficiently. The 2024-2025 convergence of free-tier LLM APIs (Claude, GPT-4) with normalized remote work expectations creates a unique window to democratize enterprise-grade career tools at zero cost.

This PRD defines the minimum viable product for a 6-7 hour hackathon sprint, prioritizing Portfolio Builder (90min), AI Mock Interviewer (75min), and Resume Optimizer (60min) as the core differentiating features. Comprehensive risk assessment and technical validation (see brainstorming session) confirms all free-tier API quotas are viable, with mitigation strategies for time pressure (emergency cut list, hourly checkpoints) and integration complexity (pre-build validation, CORS testing). Post-hackathon, the platform expands to CV Generator, Cover Letter Generator, Job Alert Engine, and Career Coaching to complete the seven-feature vision.

### Change Log

| Date | Version | Description | Author |
|------|---------|-------------|--------|
| 2025-10-26 | v1.0 | Initial PRD creation from Project Brief | John (PM Agent) |

---

## Requirements

### Functional Requirements

**FR1:** The system shall allow users to upload resume files in PDF or DOCX format with a maximum size limit of 5MB

**FR2:** The Portfolio Builder shall parse uploaded resume data and extract structured information (name, contact, experience, projects, skills, education)

**FR3:** The Portfolio Builder shall use Claude AI to generate professional portfolio websites with at least 2-3 template style options (minimal, modern, creative)

**FR4:** The Portfolio Builder shall package generated portfolios as downloadable ZIP files containing HTML/CSS assets

**FR5:** The AI Mock Interviewer shall allow users to select job role/industry from a predefined list

**FR6:** The AI Mock Interviewer shall generate 5-7 role-specific interview questions using Claude AI

**FR7:** The AI Mock Interviewer shall provide a real-time chat interface for users to submit answers to interview questions

**FR8:** The AI Mock Interviewer shall analyze user responses and provide actionable feedback on strengths and areas for improvement

**FR9:** The AI Mock Interviewer shall generate a final performance summary with overall assessment upon interview completion

**FR10:** The Resume Optimizer shall accept uploaded resumes with optional job description text input

**FR11:** The Resume Optimizer shall analyze resumes for ATS compatibility, action verbs, quantifiable achievements, and formatting issues using Claude AI

**FR12:** The Resume Optimizer shall return a prioritized list of 5-10 specific, actionable improvement suggestions

**FR13:** The Resume Optimizer shall provide before/after examples for key suggestions

**FR14:** The system shall use Supabase Magic Link for passwordless email-based authentication

**FR15:** The system shall store uploaded resume files in Supabase Storage with private access controls

**FR16:** The system shall maintain user session state across all features within a single session

**FR17:** The system shall validate file types (PDF, DOCX only) and enforce size limits before upload

**FR18:** The system shall provide clear error messages for failed uploads, parsing failures, or API errors

**FR19:** The system shall display loading states and progress indicators during AI processing operations

**FR20:** The system shall implement file type detection to prevent unsupported format uploads

### Non-Functional Requirements

**NFR1:** Claude API usage must stay under 50% of estimated token quota (targeting <50K tokens during 6-hour development sprint)

**NFR2:** Supabase storage utilization must remain under 250MB during hackathon development and testing phase

**NFR3:** Portfolio generation shall complete within 30 seconds from upload to downloadable ZIP availability

**NFR4:** AI Mock Interviewer responses shall return within 5 seconds per question/answer exchange

**NFR5:** Resume Optimizer analysis shall complete within 10 seconds of file upload

**NFR6:** The application shall support modern browsers (Chrome 90+, Firefox 88+, Safari 14+, Edge 90+) without IE11 compatibility

**NFR7:** The frontend shall be responsive and functional on desktop, tablet, and mobile devices

**NFR8:** Page load time shall be under 3 seconds on standard broadband connections

**NFR9:** The system shall handle up to 50 concurrent users during hackathon demo phase without degradation

**NFR10:** All API calls shall implement retry logic with exponential backoff for transient failures

**NFR11:** The application shall implement basic rate limiting (100 requests per hour per IP) to prevent abuse

**NFR12:** All API keys and sensitive credentials must be stored in environment variables and never committed to version control

**NFR13:** The codebase shall include a README with setup instructions enabling reproduction on another developer's machine within 15 minutes

**NFR14:** The system shall implement graceful error handling without exposing internal implementation details to users

**NFR15:** For hackathon submission, the application must be demonstrable via localhost with Loom video recording (production deployment optional)

---

## User Interface Design Goals

### Overall UX Vision

The platform prioritizes **speed to value** and **clarity over customization**. The interface should feel modern and trustworthy (reinforcing AI credibility) while remaining approachable for non-technical users. The design philosophy is "guided simplicity" - each feature presents a clear linear path (upload → process → download/review) with minimal decision points to reduce cognitive load during the stressful job search process. Visual design should convey professionalism and competence, using clean layouts, ample whitespace, and clear visual hierarchy to build user confidence in AI-generated outputs.

### Key Interaction Paradigms

- **File Upload as Primary Entry Point:** Drag-and-drop resume upload with clear visual feedback (progress bars, success states) serves as the main interaction for Portfolio Builder and Resume Optimizer
- **Conversational Interface for Mock Interviewer:** Chat-style Q&A interface with clear turn-taking (AI asks question → user responds → AI provides feedback → repeat) mimics real interview flow
- **Immediate Download/Export:** All outputs (portfolio ZIP, optimization report) provide instant download buttons without requiring account creation or email signup for hackathon demo
- **Inline Feedback & Validation:** Real-time file validation, format checking, and size limit warnings prevent user errors before submission
- **Progressive Disclosure:** Advanced options (job description for optimizer, template selection for portfolio) are available but not required, defaulting to sensible choices

### Core Screens and Views

1. **Landing Page** - Simple hero section explaining platform value proposition with 3 feature cards linking to Portfolio Builder, Mock Interviewer, Resume Optimizer
2. **Portfolio Builder Screen** - File upload area, template selection (2-3 visual previews), "Generate Portfolio" button, download ZIP upon completion
3. **Mock Interviewer Screen** - Role/industry dropdown selector, chat interface with scrollable message history, feedback display area, final summary card
4. **Resume Optimizer Screen** - Resume file upload, optional job description textarea, "Analyze Resume" button, results display with prioritized suggestions list and before/after examples
5. **Loading/Processing State** - Reusable component showing AI processing animation with estimated time remaining (used across all features)
6. **Error State** - User-friendly error messages with recovery actions ("Try uploading a different file format" or "Check your internet connection")

### Accessibility: WCAG AA

Target WCAG 2.1 Level AA compliance for hackathon MVP, focusing on:
- Keyboard navigation support for all interactive elements
- Sufficient color contrast ratios (4.5:1 for normal text)
- Alt text for images and icons
- Clear focus indicators
- Screen reader compatibility for form inputs and buttons

### Branding

**Recommended minimal, professional aesthetic:**

- **Color Palette:** Modern tech-forward scheme - primary blue (#3B82F6) for CTAs and trust signals, neutral grays for text/backgrounds, accent green (#10B981) for success states
- **Typography:** Clean sans-serif font stack (Inter, SF Pro, system fonts) prioritizing readability over personality
- **Iconography:** Simple, outline-style icons for features (portfolio, chat bubble, checkmark) to convey functionality without visual clutter
- **Tone:** Professional but approachable - avoid corporate stiffness while maintaining credibility for career advice

### Target Device and Platforms: Web Responsive

**Primary:** Desktop browsers (Chrome, Firefox, Safari, Edge) at 1440px+ viewport width (job seekers typically use laptops for serious career work)

**Secondary:** Tablet landscape mode (1024px+) with touch-optimized file upload and button sizing

**Tertiary:** Mobile responsive breakpoints (768px and 320px) with functional layouts, though mobile is not the primary use case for portfolio generation or extended mock interviews

---

## Technical Assumptions

### Repository Structure: Monorepo

**Decision:** Single Git repository with `/frontend` and `/backend` directories

**Rationale:**
- Simplifies setup for hackathon judges and future developers (single clone, single README)
- Enables atomic commits across full-stack features (frontend + backend changes committed together)
- Reduces deployment complexity during 6-hour sprint (no multi-repo coordination)
- Post-hackathon, can migrate to polyrepo if independent deployment cycles become necessary

**Implementation:** Root-level package.json for shared tooling, separate package.json in frontend/ and backend/ for dependencies

### Service Architecture: Monolith with Dual Deployment

**Decision:** Monolithic FastAPI backend (all features in single service) + Next.js frontend (separate deployment)

**Rationale:**
- **FastAPI Backend Monolith:** All 3 features (Portfolio, Interviewer, Optimizer) share resume parsing logic and Claude AI integration, making separation premature. Adequate for <1000 users. Faster development than microservices (no inter-service communication overhead).
- **Next.js Frontend:** Separate deployment from backend enables Vercel hosting (optimal for Next.js), while backend can deploy to Railway/Render. API routes in Next.js handle client-side logic only, not AI processing.
- **Critical Trade-off:** Dual deployment adds CORS complexity but leverages Python's resume parsing libraries (PyPDF2, python-docx) which don't have equivalent JavaScript quality. Alternative considered: Next.js API routes only, but parsing quality risk too high for 6-hour sprint.

**Future Scaling Path:** Split AI processing into separate microservice when traffic demands (estimated >5000 MAU)

### Testing Requirements: Unit Tests + Manual E2E for Hackathon

**Decision:** Focused testing strategy optimized for 6-hour timeline

**Testing Pyramid for MVP:**
- **Unit Tests:** Critical business logic only (resume parsing, data structuring, file validation) - target 50%+ coverage for backend services
- **Integration Tests:** SKIP for hackathon sprint (API contract testing can wait until post-hackathon)
- **End-to-End Tests:** Manual testing via Loom demo recording (validates complete user flows without automation overhead)
- **Manual Test Convenience:** Include sample resumes in `/test-data` directory and Postman/Thunder Client collection for API endpoint testing

**Rationale:** Automated E2E testing (Playwright, Cypress) would consume 60-90 minutes of sprint time with diminishing returns for one-time demo. Manual testing during Loom recording proves functionality. Post-hackathon, add integration and E2E tests before public launch.

**Post-Hackathon Enhancement:** Full testing pyramid (unit + integration + E2E) before production deployment

### Additional Technical Assumptions and Requests

**Frontend Stack:**
- **Framework:** Next.js 14+ (App Router, React Server Components where beneficial, API routes for client-side logic)
- **UI Library:** Tailwind CSS 3+ for rapid styling, shadcn/ui or Headless UI for pre-built components (buttons, modals, file upload)
- **State Management:** React Context API for global state (auth tokens, user session) - no Redux/Zustand complexity needed for MVP
- **PDF Generation:** @react-pdf/renderer for client-side portfolio PDF generation (zero backend cost, integrates with React components)
- **File Upload:** react-dropzone for drag-and-drop UX with file type validation and preview support
- **HTTP Client:** Fetch API (native) or axios for backend API calls with retry logic

**Backend Stack:**
- **Framework:** FastAPI (Python 3.10+) with async/await for concurrent AI requests
- **Resume Parsing:**
  - PyPDF2 for PDF text extraction
  - python-docx for DOCX parsing
  - python-magic for file type detection and validation
- **AI Integration:**
  - Primary: Anthropic Claude API (Claude 3.5 Sonnet for balance of speed/quality/cost)
  - Fallback: OpenRouter configured but not primary (for quota exhaustion scenarios)
  - Response caching during development: JSON file cache wrapper to preserve API quota
- **API Documentation:** FastAPI auto-generated Swagger docs at `/docs` endpoint
- **CORS Middleware:** FastAPI CORS configuration allowing localhost:3000 (dev) and production frontend domain
- **Environment Management:** python-dotenv for .env file loading, pydantic for configuration validation

**Database & Storage:**
- **Database:** Supabase PostgreSQL (managed, free tier: 500MB database)
  - User accounts table (if auth implemented)
  - Resume metadata table (upload timestamp, file size, parsing status)
  - Session data table (mock interview history, optional)
- **File Storage:** Supabase Storage (1GB free tier, S3-compatible API)
  - Private bucket for resume uploads with Row Level Security (RLS) policies
  - Automatic file cleanup after 90 days (GDPR-friendly retention)
- **Caching:** SKIP Redis for MVP to reduce complexity; use in-memory caching only

**Authentication & Security:**
- **Auth Provider:** Supabase Auth with Magic Link (passwordless email-based)
- **Session Management:** Supabase client-side session tokens (auto-refresh)
- **API Security:**
  - Rate limiting: 100 requests/hour per IP (FastAPI middleware)
  - File validation: Type checking, size limits (5MB max), malware scanning SKIPPED for MVP
  - Environment variables: All API keys in .env (never committed), .gitignore configured
- **CORS:** FastAPI middleware allowing specific origins only (no wildcard *)

**Hosting & Deployment (Post-Hackathon):**
- **Frontend Hosting:** Vercel (Next.js native platform, free tier, automatic deployments from Git)
- **Backend Hosting:** Railway or Render (FastAPI hosting, free tier with Docker support, auto-scaling)
- **Hackathon Deployment:** OPTIONAL - localhost + Loom video is sufficient for submission
- **Domain:** Custom domain post-launch (e.g., aicareeraccel.com), free Vercel/Railway subdomains for MVP

**Development Environment:**
- **Version Control:** Git with GitHub/GitLab repository
- **Branch Strategy:** Simple main + feature branches for hackathon (no GitFlow complexity)
- **Commit Strategy:** Commit after EACH feature completion (Portfolio → commit, Interviewer → commit, Optimizer → commit) for recoverable state
- **IDE Setup:** VSCode with Python, ESLint, Prettier, Tailwind CSS IntelliSense extensions recommended
- **Environment Variables Template:** .env.example file with placeholder values for all required API keys

**External API Integrations:**
- **Claude API:** Anthropic SDK (Python `anthropic` package), API key in environment variables, ~$0.003-0.015 per 1K tokens
- **Supabase:** JavaScript SDK for frontend (@supabase/supabase-js), Python SDK for backend (supabase-py)
- **SendGrid:** SKIP for hackathon MVP (mock email UI only), integrate post-hackathon for Job Alerts
- **Adzuna Job Search API:** SKIP for hackathon MVP (demo search UI only), integrate post-hackathon

**Code Quality & Standards:**
- **Linting:** ESLint for frontend (Next.js recommended config), Black + Flake8 for backend Python
- **Formatting:** Prettier for frontend (auto-format on save), Black for backend
- **Type Safety:** TypeScript for frontend (strict mode), Python type hints for backend functions
- **Documentation:** Inline comments for complex logic, README with setup instructions, API endpoint documentation via FastAPI Swagger

**Performance Optimization:**
- **Frontend:** Code-splitting for PDF generation component (lazy load @react-pdf/renderer), image optimization via Next.js Image component
- **Backend:** Async/await for concurrent AI requests, connection pooling for Supabase database
- **Caching Strategy:** Claude AI response caching during development only (JSON file cache), no production caching for MVP

**Monitoring & Debugging (Minimal for Hackathon):**
- **Logging:** Python `logging` module for backend (INFO level), console.log for frontend debugging
- **Error Tracking:** SKIP Sentry/Rollbar for MVP, add post-hackathon
- **Analytics:** SKIP Google Analytics/Mixpanel for MVP, add post-hackathon
- **Cost Monitoring:** Manual Claude API usage dashboard checks during development

---

## Epic List

### Epic 1: Foundation & Portfolio Builder
**Goal:** Establish project infrastructure (repository, framework setup, CI/CD basics, CORS configuration) and deliver the first high-value feature - Portfolio Builder - as a complete, testable vertical slice.

### Epic 2: AI Mock Interviewer
**Goal:** Build the conversational AI Mock Interviewer feature with role selection, question generation, real-time chat interface, and performance feedback as a complete end-to-end user experience.

### Epic 3: Resume Optimizer & Polish
**Goal:** Deliver the Resume Optimizer analysis feature with ATS feedback and actionable suggestions, then polish the overall application with error handling, loading states, and documentation for hackathon submission.

---

## Epic 1: Foundation & Portfolio Builder

**Goal:** Establish project infrastructure (monorepo structure, FastAPI backend, Next.js frontend, Supabase integration, CORS configuration) while delivering the Portfolio Builder feature as the first complete vertical slice. By the end of this epic, users can upload a resume, generate a professional portfolio website, and download it as a ZIP file.

**Time Allocation:** Hours 0-2 (120 minutes total)

---

### Story 1.1: Initialize Project Repository and Development Environment

**As a** developer,
**I want** a properly configured monorepo with FastAPI backend and Next.js frontend scaffolding,
**so that** I have a working development environment with version control and dependency management.

#### Acceptance Criteria

1. Git repository initialized with `.gitignore` excluding `.env`, `node_modules/`, `__pycache__/`, `*.pyc`
2. Monorepo structure created with `/frontend` and `/backend` directories
3. Backend directory contains initialized FastAPI project with `main.py`, `requirements.txt`, and virtual environment
4. Frontend directory contains initialized Next.js 14+ project with TypeScript and Tailwind CSS configured
5. Root-level `README.md` includes setup instructions for installing dependencies and running both services
6. `.env.example` file created listing all required environment variables (CLAUDE_API_KEY, SUPABASE_URL, SUPABASE_ANON_KEY, SUPABASE_SERVICE_KEY)
7. Both backend (`uvicorn main:app --reload`) and frontend (`npm run dev`) start successfully on localhost:8000 and localhost:3000 respectively
8. Initial commit pushed to Git repository with message "Initial project setup"

---

### Story 1.2: Configure Supabase Integration and CORS

**As a** developer,
**I want** Supabase database, storage, and auth configured with CORS middleware enabling frontend-backend communication,
**so that** the application can store user data and uploaded files securely with proper cross-origin access.

#### Acceptance Criteria

1. Supabase project created with PostgreSQL database and Storage bucket named `resume-uploads` configured with private access
2. Supabase client initialized in frontend (`/frontend/lib/supabase.ts`) using `@supabase/supabase-js` with anon key
3. Supabase client initialized in backend (`/backend/services/supabase_service.py`) using `supabase-py` with service role key
4. FastAPI CORS middleware configured allowing origins `http://localhost:3000` with credentials support
5. Test endpoint created at `GET /api/health` returning `{"status": "healthy", "timestamp": "..."}`
6. Frontend successfully calls backend health endpoint and displays response (validates CORS configuration)
7. Test file upload to Supabase Storage from backend succeeds and returns public URL
8. Database table `resume_metadata` created with columns: `id` (UUID, primary key), `user_id` (UUID, nullable), `filename` (text), `file_size` (integer), `upload_timestamp` (timestamp), `parsing_status` (text)

---

### Story 1.3: Build Resume Parsing Service

**As a** developer,
**I want** a reusable resume parsing service that extracts structured data from PDF and DOCX files,
**so that** Portfolio Builder and other features can convert uploaded resumes into structured JSON.

#### Acceptance Criteria

1. Resume parser service created at `/backend/services/resume_parser.py` with function `parse_resume(file_path: str) -> dict`
2. PyPDF2 integration extracts text from PDF files successfully
3. python-docx integration extracts text from DOCX files successfully
4. python-magic validates file type before parsing and rejects unsupported formats with clear error message
5. Parser returns structured JSON with fields: `name`, `email`, `phone`, `summary`, `experience` (list), `education` (list), `skills` (list), `projects` (list)
6. Service handles parsing errors gracefully and returns error object with `{"success": false, "error": "description"}`
7. Unit tests validate parsing with 3 sample resumes (1 PDF, 1 DOCX, 1 malformed file expecting error)
8. Sample test resumes added to `/backend/test-data/` directory for development testing

---

### Story 1.4: Implement Claude AI Portfolio Generation Service

**As a** developer,
**I want** a service that takes parsed resume data and uses Claude AI to generate structured portfolio content,
**so that** the Portfolio Builder can create professional portfolio websites from resume information.

#### Acceptance Criteria

1. AI service created at `/backend/services/ai_service.py` with function `generate_portfolio_content(resume_data: dict) -> dict`
2. Anthropic Claude SDK integrated with API key loaded from environment variables
3. Claude API prompt engineered to transform resume JSON into portfolio sections: `about`, `projects`, `skills`, `experience`, `contact`
4. AI service includes retry logic with exponential backoff (max 3 retries) for transient API failures
5. Service validates Claude API response and ensures all required portfolio sections are present
6. Response caching implemented during development (JSON file cache at `/backend/.cache/` to preserve API quota)
7. Error handling returns structured error for API failures: `{"success": false, "error": "Claude API unavailable"}`
8. Manual test with 1 sample resume confirms Claude generates realistic portfolio content within 10 seconds

---

### Story 1.5: Create Portfolio Builder Backend API Endpoint

**As a** frontend developer,
**I want** a REST API endpoint that accepts resume uploads and returns generated portfolio data,
**so that** the frontend can trigger portfolio generation and receive structured content.

#### Acceptance Criteria

1. POST endpoint created at `/api/portfolio/generate` accepting multipart/form-data file upload
2. Endpoint validates file type (PDF or DOCX only) and file size (max 5MB) before processing
3. Uploaded file saved to Supabase Storage bucket `resume-uploads` with unique filename (UUID + original extension)
4. Resume parser service called with uploaded file path, returning structured resume data
5. Claude AI service called with parsed resume data, returning portfolio content
6. Endpoint returns JSON response: `{"success": true, "portfolio": {...}, "resume_id": "uuid"}`
7. Error responses include appropriate HTTP status codes: 400 for validation errors, 500 for server errors, 413 for file too large
8. FastAPI auto-generated Swagger docs (`/docs`) display endpoint with example request/response
9. Manual test via Postman/Thunder Client with sample resume confirms end-to-end flow works

---

### Story 1.6: Build Portfolio Builder Frontend UI

**As a** job seeker,
**I want** a simple interface to upload my resume and select a portfolio template,
**so that** I can generate a professional portfolio website quickly.

#### Acceptance Criteria

1. Portfolio Builder page created at `/frontend/app/portfolio/page.tsx` with clean, modern layout
2. react-dropzone integrated for drag-and-drop file upload with visual feedback (hover state, file preview)
3. File validation on client-side checks file type (PDF/DOCX) and size (max 5MB) before upload, displaying error messages
4. Template selection UI displays 2-3 portfolio template options with visual preview thumbnails (minimal, modern, creative)
5. "Generate Portfolio" button triggers file upload to backend `/api/portfolio/generate` endpoint
6. Loading state displayed during AI processing with spinner and text "Generating your portfolio..."
7. Success state displays preview of generated portfolio content with download button
8. Error states show user-friendly messages for common failures: "File too large (max 5MB)", "Unsupported file format", "Processing failed, please try again"
9. Portfolio Builder page accessible from Landing Page feature card

---

### Story 1.7: Implement Portfolio HTML Template Generation and Download

**As a** job seeker,
**I want** to download my generated portfolio as a complete HTML/CSS package,
**so that** I can host it on my own domain or share it with potential employers.

#### Acceptance Criteria

1. Portfolio template service created at `/backend/services/portfolio_template.py` with function `generate_html(portfolio_data: dict, template_style: str) -> str`
2. Two pre-designed HTML/CSS portfolio templates implemented: "minimal" (clean single-page) and "modern" (multi-section with animations)
3. Template engine (Jinja2 or string interpolation) populates portfolio data into HTML templates
4. Generated HTML includes inline CSS or separate `styles.css` file for styling
5. ZIP packaging utility bundles HTML, CSS, and any assets (fonts, icons) into downloadable archive
6. Backend endpoint `GET /api/portfolio/download/{resume_id}` returns ZIP file with appropriate headers (`Content-Type: application/zip`, `Content-Disposition: attachment`)
7. Frontend download button triggers file download in browser without page reload
8. Downloaded ZIP file extracts successfully and portfolio HTML opens in browser displaying all sections correctly
9. Manual end-to-end test: upload resume → select template → generate → download → extract → open in browser (working portfolio site)

---

### Story 1.8: Create Basic Landing Page with Feature Navigation

**As a** job seeker visiting the platform,
**I want** a clear landing page explaining the platform value and linking to available features,
**so that** I understand what the platform offers and can access Portfolio Builder easily.

#### Acceptance Criteria

1. Landing page created at `/frontend/app/page.tsx` with hero section stating platform value proposition
2. Three feature cards displayed: "Portfolio Builder", "Mock Interviewer" (coming soon badge), "Resume Optimizer" (coming soon badge)
3. Portfolio Builder card includes icon, title, 1-sentence description, and "Try It Now" button linking to `/portfolio`
4. Responsive layout works on desktop (1440px+), tablet (768px+), and mobile (320px+) viewports
5. Tailwind CSS styling follows modern design aesthetic with proper color contrast (WCAG AA compliant)
6. Navigation header includes platform logo/name and links to features
7. Footer includes basic text: "Built for [Hackathon Name] - Powered by Claude AI"
8. Page loads in under 2 seconds on localhost with no console errors

---

## Epic 2: AI Mock Interviewer

**Goal:** Build a conversational AI Mock Interviewer that allows job seekers to practice interviews with role-specific questions, receive real-time feedback on their answers, and get a comprehensive performance summary. This epic delivers a unique differentiating feature that competitors lack.

**Time Allocation:** Hours 3-4.5 (90 minutes total)

---

### Story 2.1: Create Interview Question Generation Service

**As a** developer,
**I want** a service that generates role-specific interview questions using Claude AI,
**so that** the Mock Interviewer can provide relevant, tailored questions for different job roles.

#### Acceptance Criteria

1. Interview service created at `/backend/services/interview_service.py` with function `generate_questions(role: str, industry: str, num_questions: int) -> list`
2. Claude AI prompt engineered to generate realistic interview questions for specified role (e.g., "Software Engineer", "Marketing Manager", "Data Analyst")
3. Service returns list of 5-7 questions with structure: `[{"id": 1, "question": "...", "category": "behavioral|technical|situational"}]`
4. Questions include mix of behavioral (STAR method), technical (role-specific skills), and situational (problem-solving) types
5. Service validates Claude API response ensures minimum 5 questions returned
6. Error handling returns structured error if AI generation fails: `{"success": false, "error": "Question generation failed"}`
7. Manual test with 3 different roles (e.g., "Software Engineer", "Sales Representative", "Product Manager") confirms diverse, relevant questions
8. Question generation completes within 10 seconds for typical request

---

### Story 2.2: Build Interview Response Evaluation Service

**As a** developer,
**I want** a service that analyzes user interview answers and provides constructive feedback,
**so that** job seekers receive actionable guidance on improving their responses.

#### Acceptance Criteria

1. Evaluation function added to `/backend/services/interview_service.py`: `evaluate_answer(question: str, user_answer: str, role: str) -> dict`
2. Claude AI prompt engineered to analyze answer quality considering: relevance, structure (STAR format for behavioral), specificity, clarity, confidence indicators
3. Service returns feedback with structure: `{"strengths": ["..."], "improvements": ["..."], "score": 0-10, "revised_example": "..."}`
4. Feedback is constructive and encouraging, avoiding harsh criticism while providing specific improvement suggestions
5. Service handles edge cases: very short answers (<20 words), off-topic responses, "I don't know" answers with appropriate feedback
6. Manual test with 5 sample question/answer pairs confirms useful, varied feedback
7. Evaluation completes within 5 seconds per answer
8. Service includes optional caching for development to preserve API quota

---

### Story 2.3: Create Mock Interviewer Backend API Endpoints

**As a** frontend developer,
**I want** REST API endpoints to start interviews, submit answers, and retrieve feedback,
**so that** the frontend can orchestrate the interview conversation flow.

#### Acceptance Criteria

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

### Story 2.4: Build Mock Interviewer Chat Interface

**As a** job seeker,
**I want** a conversational chat interface to practice interviews,
**so that** I can answer questions in a realistic, interactive environment.

#### Acceptance Criteria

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

### Story 2.5: Implement Interview Performance Summary

**As a** job seeker,
**I want** a comprehensive summary of my interview performance,
**so that** I can understand my overall strengths and areas for improvement.

#### Acceptance Criteria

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

### Story 2.6: Add Mock Interviewer to Landing Page Navigation

**As a** job seeker,
**I want** to access the Mock Interviewer feature from the landing page,
**so that** I can easily discover and use this feature.

#### Acceptance Criteria

1. Mock Interviewer feature card on Landing Page updated to remove "coming soon" badge
2. Feature card includes icon (chat bubble or microphone), title, 1-sentence description
3. "Try It Now" button links to `/interview` page
4. Feature card highlighted as "unique differentiator" or "only available here" with visual indicator
5. Navigation header updated to include "Mock Interviewer" link
6. Landing page feature cards reordered to prioritize Mock Interviewer as second feature (after Portfolio Builder)
7. No broken links or console errors after navigation changes

---

## Epic 3: Resume Optimizer & Polish

**Goal:** Deliver the Resume Optimizer feature that analyzes resumes against job descriptions and provides actionable ATS-compatible improvement suggestions. Complete the hackathon submission with comprehensive error handling, loading states, documentation, and Loom demo recording.

**Time Allocation:** Hours 4.5-6 (90 minutes total)

---

### Story 3.1: Create Resume Analysis Service

**As a** developer,
**I want** a service that analyzes resumes for ATS compatibility and improvement opportunities,
**so that** job seekers receive specific, actionable feedback on their resume quality.

#### Acceptance Criteria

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

### Story 3.2: Build Resume Optimizer Backend API Endpoint

**As a** frontend developer,
**I want** a REST API endpoint that accepts resume uploads with optional job descriptions and returns optimization analysis,
**so that** the frontend can display actionable improvement suggestions to users.

#### Acceptance Criteria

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

### Story 3.3: Build Resume Optimizer Frontend UI

**As a** job seeker,
**I want** an interface to upload my resume and optionally paste a job description to receive improvement suggestions,
**so that** I can optimize my resume for ATS systems and specific job applications.

#### Acceptance Criteria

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

### Story 3.4: Add Resume Optimizer to Landing Page Navigation

**As a** job seeker,
**I want** to access the Resume Optimizer feature from the landing page,
**so that** I can easily discover and use this feature.

#### Acceptance Criteria

1. Resume Optimizer feature card on Landing Page updated to remove "coming soon" badge
2. Feature card includes icon (checkmark or magnifying glass), title, 1-sentence description emphasizing ATS optimization
3. "Try It Now" button links to `/optimizer` page
4. Navigation header updated to include "Resume Optimizer" link
5. All three features (Portfolio Builder, Mock Interviewer, Resume Optimizer) now accessible from landing page
6. No broken links or console errors after navigation changes
7. Landing page fully responsive on desktop, tablet, mobile viewports

---

### Story 3.5: Implement Comprehensive Error Handling and Loading States

**As a** job seeker,
**I want** clear feedback when something goes wrong or while operations are processing,
**so that** I understand system status and can take appropriate recovery actions.

#### Acceptance Criteria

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

### Story 3.6: Add Rate Limiting and Security Hardening

**As a** platform operator,
**I want** basic rate limiting and security measures in place,
**so that** the application is protected from abuse and common vulnerabilities.

#### Acceptance Criteria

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

### Story 3.7: Create Comprehensive Documentation and README

**As a** developer or judge evaluating the project,
**I want** clear documentation explaining how to set up and run the application,
**so that** I can reproduce the demo environment on my own machine within 15 minutes.

#### Acceptance Criteria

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

### Story 3.8: Final Polish and Loom Demo Recording

**As a** hackathon participant,
**I want** a polished, bug-free demo that showcases all three features,
**so that** I can submit a compelling Loom video demonstrating the platform's value.

#### Acceptance Criteria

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

## Checklist Results Report

### Executive Summary

**Overall PRD Completeness:** 92%
**MVP Scope Appropriateness:** Just Right (with minor time pressure concerns)
**Readiness for Architecture Phase:** **READY**
**Most Critical Concerns:**
- Epic time allocations slightly exceed 6-hour constraint (requires efficiency focus)
- Authentication implementation decision needs clarification (include vs. skip for hackathon)
- Session management strategy for Mock Interviewer needs architect validation

### Category Analysis

| Category | Status | Critical Issues |
|----------|--------|----------------|
| 1. Problem Definition & Context | **PASS** | None - well-documented in Brief reference |
| 2. MVP Scope Definition | **PASS** | Minor: Time estimates total 8-9 hours vs. 6-hour target |
| 3. User Experience Requirements | **PASS** | None - comprehensive UI goals with clear constraints |
| 4. Functional Requirements | **PASS** | Minor: FR14 (auth) may be out of scope for 6-hour sprint |
| 5. Non-Functional Requirements | **PASS** | None - specific, testable NFRs with clear metrics |
| 6. Epic & Story Structure | **PASS** | Minor: Epic 2 and 3 slightly oversized (2.5-3.5 hours each) |
| 7. Technical Guidance | **PASS** | None - excellent technical detail and rationale |
| 8. Cross-Functional Requirements | **PARTIAL** | Data schema partially defined; needs completion in architecture |
| 9. Clarity & Communication | **PASS** | None - clear, well-structured documentation |

### Top Issues by Priority

#### BLOCKERS
*None identified - PRD is ready for architect*

#### HIGH Priority

1. **Time Budget Realism** - Story estimates total 8-9 hours across 3 epics vs. 6-hour hackathon constraint
   - **Impact:** Risk of incomplete features if estimates are accurate
   - **Recommendation:** Architect should identify opportunities for efficiency or pre-build preparation

2. **Authentication Scope Ambiguity** - FR14 specifies Supabase Magic Link, but Technical Assumptions suggest auth may be optional
   - **Impact:** Architect may spend 30-45 minutes on non-essential feature
   - **Recommendation:** Explicitly decide: skip auth for hackathon or include with session-only implementation

#### MEDIUM Priority

3. **Session Management Strategy** - Mock Interviewer stories assume in-memory session storage, but long-term viability unclear
   - **Impact:** Architect needs to design session persistence approach
   - **Recommendation:** Architect should validate in-memory vs. database trade-offs

4. **Portfolio Template Implementation** - Stories don't specify if templates are pre-built HTML or dynamically generated
   - **Impact:** Implementation approach significantly affects development time
   - **Recommendation:** Architect should choose: static pre-built templates (faster) vs. Jinja2 generation (more flexible)

5. **Error Handling Distribution** - Story 3.5 concentrates error handling in Epic 3, but earlier epics need basic error handling
   - **Impact:** Technical debt accumulates if ignored in Epics 1-2
   - **Recommendation:** Architect should plan minimal error handling for each epic, enhanced in Epic 3

#### LOW Priority

6. **Database Schema Completeness** - Only `resume_metadata` table defined; interview sessions and portfolio data storage unclear
   - **Impact:** Architect will need to design additional schemas
   - **Recommendation:** Architect can define schemas iteratively during implementation

### MVP Scope Assessment

**Scope Appropriateness:** Just Right (with caution)

**Strengths:**
- Clear prioritization of 3 core features over 7 total features
- Emergency cut list documented in Brief (Career Coaching, Job Alerts can be sacrificed)
- Each epic delivers standalone value
- Stories sized for AI agent execution (2-4 hour focus sessions)

**Time Realism Concerns:**
- 22 stories in 6 hours = 16 minutes per story average (optimistic)
- Epic 1 estimate: 3.5-4.5 hours (exceeds 120-min allocation)
- Epic 2 estimate: 2.5-3 hours (exceeds 90-min allocation)
- Epic 3 estimate: 2.5-3.5 hours (exceeds 90-min allocation)
- **Total: 8.5-11 hours realistic vs. 6-hour target**

**Recommended Scope Adjustments:**
1. **Defer authentication (FR14)** - Save 30-45 minutes, use session-only for demo
2. **Simplify Story 1.8 (Landing Page)** - Basic hero + feature links only, defer polish
3. **Combine Stories 2.4 and 2.5** - Build chat with summary in single story
4. **Defer Story 3.6 (Rate Limiting)** - Add post-hackathon unless extra time available

### Technical Readiness

**Clarity of Technical Constraints:** Excellent

**Well-Defined:**
- Complete technology stack with version requirements
- Clear architectural decisions (monorepo, dual deployment, testing strategy)
- Explicit API integrations with fallback strategies
- Performance targets (NFR3-5: 30s portfolio, 5s chat, 10s optimizer)
- Security baseline (rate limiting, CORS, file validation)

**Areas Needing Architect Investigation:**
1. **CORS Configuration Validation** - FastAPI + Next.js CORS must be tested before Hour 0
2. **PyPDF2 Parsing Success Rate** - Validate with diverse resume samples pre-sprint
3. **Claude API Latency** - Benchmark actual response times for real-time chat viability
4. **Portfolio Template Engine Choice** - Jinja2 vs. static HTML vs. React component rendering
5. **Session Storage Persistence** - In-memory dict vs. database vs. Redis for interview sessions

**Identified Technical Risks:**

**High Risk:**
- CORS Integration Complexity: Dual deployment adds cross-origin complexity; MUST validate before sprint
- Time Pressure: 6-hour constraint with 8-9 hour realistic estimate requires ruthless efficiency

**Medium Risk:**
- Resume Parsing Quality: PyPDF2 may fail on complex PDFs; need fallback to manual text input
- Claude API Availability: Free-tier quotas validated, but need OpenRouter fallback tested

**Low Risk:**
- Supabase Free Tier: Quotas well above needs, minimal risk
- Deployment Complexity: Optional for hackathon (localhost + Loom), low risk

### Recommendations

**Immediate Actions (Before Architect Begins):**

1. **Clarify Authentication Scope**
   - Decision needed: Include Supabase Magic Link auth or skip entirely for hackathon?
   - If include: Architect budgets 30-45 minutes in Epic 1
   - If skip: Remove FR14, update Story 1.2 to exclude auth setup, use session-only state

2. **Acknowledge Time Budget Reality**
   - Accept: 6-hour target is aspirational; realistic estimate is 8-9 hours
   - Mitigation: Pre-build validation (Hour 0 prep), ruthless efficiency, emergency cut list ready
   - Communication: Set expectation that 7-hour actual execution is success

3. **Prioritize Pre-Sprint Validation**
   - CRITICAL: Test CORS configuration (FastAPI + Next.js) before Hour 0
   - CRITICAL: Validate PyPDF2 with 3+ diverse resume samples
   - Important: Benchmark Claude API latency for chat response viability

### Final Validation Decision

**✅ READY FOR ARCHITECT**

The PRD and epics are comprehensive, properly structured, and ready for architectural design. The identified issues are minor refinements, not blockers. The architect has sufficient detail to design complete system architecture, define API contracts and database schemas, and make informed technical trade-off decisions.

**Confidence Level:** High (92%)

**Primary Success Factor:** Acknowledge 8-9 hour realistic timeline vs. 6-hour aspirational goal, plan accordingly with emergency cuts.

---

## Next Steps

### UX Expert Prompt

Review this PRD and create detailed UX/UI specifications for the AI Career Acceleration Platform. Focus on:

- Detailed wireframes for all 6 core screens (Landing, Portfolio Builder, Mock Interviewer, Resume Optimizer, Loading States, Error States)
- Component library definition (buttons, file upload, chat interface, results display)
- Interaction patterns and micro-interactions
- Responsive breakpoint specifications
- Accessibility implementation details for WCAG AA compliance

Reference the "User Interface Design Goals" section for high-level vision and constraints.

### Architect Prompt

Review this PRD and create the technical architecture specification for the AI Career Acceleration Platform. Focus on:

- Detailed system architecture diagram (FastAPI backend, Next.js frontend, Supabase, Claude API integration)
- API contract specifications (all endpoints with request/response schemas)
- Database schema design (PostgreSQL tables, relationships, indexes)
- Service layer architecture (resume parser, AI service, interview service, portfolio generator)
- Error handling and retry strategies
- Security implementation details (rate limiting, CORS, file validation, authentication)
- Deployment architecture (local development, Vercel, Railway/Render)
- Testing strategy implementation

Reference the "Technical Assumptions" section for technology stack decisions and constraints. Pay special attention to the 6-hour hackathon timeline constraint when making architectural trade-offs.
