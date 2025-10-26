# Epic 1: Foundation & Portfolio Builder

**Goal:** Establish project infrastructure (monorepo structure, FastAPI backend, Next.js frontend, Supabase integration, CORS configuration) while delivering the Portfolio Builder feature as the first complete vertical slice. By the end of this epic, users can upload a resume, generate a professional portfolio website, and download it as a ZIP file.

**Time Allocation:** Hours 0-2 (120 minutes total)

---

## Story 1.1: Initialize Project Repository and Development Environment

**As a** developer,
**I want** a properly configured monorepo with FastAPI backend and Next.js frontend scaffolding,
**so that** I have a working development environment with version control and dependency management.

### Acceptance Criteria

1. Git repository initialized with `.gitignore` excluding `.env`, `node_modules/`, `__pycache__/`, `*.pyc`
2. Monorepo structure created with `/frontend` and `/backend` directories
3. Backend directory contains initialized FastAPI project with `main.py`, `requirements.txt`, and virtual environment
4. Frontend directory contains initialized Next.js 14+ project with TypeScript and Tailwind CSS configured
5. Root-level `README.md` includes setup instructions for installing dependencies and running both services
6. `.env.example` file created listing all required environment variables (CLAUDE_API_KEY, SUPABASE_URL, SUPABASE_ANON_KEY, SUPABASE_SERVICE_KEY)
7. Both backend (`uvicorn main:app --reload`) and frontend (`npm run dev`) start successfully on localhost:8000 and localhost:3000 respectively
8. Initial commit pushed to Git repository with message "Initial project setup"

---

## Story 1.2: Configure Supabase Integration and CORS

**As a** developer,
**I want** Supabase database, storage, and auth configured with CORS middleware enabling frontend-backend communication,
**so that** the application can store user data and uploaded files securely with proper cross-origin access.

### Acceptance Criteria

1. Supabase project created with PostgreSQL database and Storage bucket named `resume-uploads` configured with private access
2. Supabase client initialized in frontend (`/frontend/lib/supabase.ts`) using `@supabase/supabase-js` with anon key
3. Supabase client initialized in backend (`/backend/services/supabase_service.py`) using `supabase-py` with service role key
4. FastAPI CORS middleware configured allowing origins `http://localhost:3000` with credentials support
5. Test endpoint created at `GET /api/health` returning `{"status": "healthy", "timestamp": "..."}`
6. Frontend successfully calls backend health endpoint and displays response (validates CORS configuration)
7. Test file upload to Supabase Storage from backend succeeds and returns public URL
8. Database table `resume_metadata` created with columns: `id` (UUID, primary key), `user_id` (UUID, nullable), `filename` (text), `file_size` (integer), `upload_timestamp` (timestamp), `parsing_status` (text)

---

## Story 1.3: Build Resume Parsing Service

**As a** developer,
**I want** a reusable resume parsing service that extracts structured data from PDF and DOCX files,
**so that** Portfolio Builder and other features can convert uploaded resumes into structured JSON.

### Acceptance Criteria

1. Resume parser service created at `/backend/services/resume_parser.py` with function `parse_resume(file_path: str) -> dict`
2. PyPDF2 integration extracts text from PDF files successfully
3. python-docx integration extracts text from DOCX files successfully
4. python-magic validates file type before parsing and rejects unsupported formats with clear error message
5. Parser returns structured JSON with fields: `name`, `email`, `phone`, `summary`, `experience` (list), `education` (list), `skills` (list), `projects` (list)
6. Service handles parsing errors gracefully and returns error object with `{"success": false, "error": "description"}`
7. Unit tests validate parsing with 3 sample resumes (1 PDF, 1 DOCX, 1 malformed file expecting error)
8. Sample test resumes added to `/backend/test-data/` directory for development testing

---

## Story 1.4: Implement Claude AI Portfolio Generation Service

**As a** developer,
**I want** a service that takes parsed resume data and uses Claude AI to generate structured portfolio content,
**so that** the Portfolio Builder can create professional portfolio websites from resume information.

### Acceptance Criteria

1. AI service created at `/backend/services/ai_service.py` with function `generate_portfolio_content(resume_data: dict) -> dict`
2. Anthropic Claude SDK integrated with API key loaded from environment variables
3. Claude API prompt engineered to transform resume JSON into portfolio sections: `about`, `projects`, `skills`, `experience`, `contact`
4. AI service includes retry logic with exponential backoff (max 3 retries) for transient API failures
5. Service validates Claude API response and ensures all required portfolio sections are present
6. Response caching implemented during development (JSON file cache at `/backend/.cache/` to preserve API quota)
7. Error handling returns structured error for API failures: `{"success": false, "error": "Claude API unavailable"}`
8. Manual test with 1 sample resume confirms Claude generates realistic portfolio content within 10 seconds

---

## Story 1.5: Create Portfolio Builder Backend API Endpoint

**As a** frontend developer,
**I want** a REST API endpoint that accepts resume uploads and returns generated portfolio data,
**so that** the frontend can trigger portfolio generation and receive structured content.

### Acceptance Criteria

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

## Story 1.6: Build Portfolio Builder Frontend UI

**As a** job seeker,
**I want** a simple interface to upload my resume and select a portfolio template,
**so that** I can generate a professional portfolio website quickly.

### Acceptance Criteria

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

## Story 1.7: Implement Portfolio HTML Template Generation and Download

**As a** job seeker,
**I want** to download my generated portfolio as a complete HTML/CSS package,
**so that** I can host it on my own domain or share it with potential employers.

### Acceptance Criteria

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

## Story 1.8: Create Basic Landing Page with Feature Navigation

**As a** job seeker visiting the platform,
**I want** a clear landing page explaining the platform value and linking to available features,
**so that** I understand what the platform offers and can access Portfolio Builder easily.

### Acceptance Criteria

1. Landing page created at `/frontend/app/page.tsx` with hero section stating platform value proposition
2. Three feature cards displayed: "Portfolio Builder", "Mock Interviewer" (coming soon badge), "Resume Optimizer" (coming soon badge)
3. Portfolio Builder card includes icon, title, 1-sentence description, and "Try It Now" button linking to `/portfolio`
4. Responsive layout works on desktop (1440px+), tablet (768px+), and mobile (320px+) viewports
5. Tailwind CSS styling follows modern design aesthetic with proper color contrast (WCAG AA compliant)
6. Navigation header includes platform logo/name and links to features
7. Footer includes basic text: "Built for [Hackathon Name] - Powered by Claude AI"
8. Page loads in under 2 seconds on localhost with no console errors

---
