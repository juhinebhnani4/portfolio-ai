# Portfolio AI - Final Implementation Checklist

**Project**: Portfolio AI Platform
**Total Stories**: 22 (Epic 1: 8, Epic 2: 6, Epic 3: 8)
**Estimated Time**: 6 hours (360 minutes)
**Validation Status**: ✅ ALL STORIES READY FOR IMPLEMENTATION
**Implementation Readiness**: 10/10

---

## **QUICK START**

### **Prerequisites Checklist**
- [ ] Python 3.10+ installed (`python --version`)
- [ ] Node.js 18+ installed (`node --version`)
- [ ] Git installed and configured
- [ ] Claude API key obtained (https://console.anthropic.com)
- [ ] Supabase project created (https://supabase.com)

### **Environment Setup**
- [ ] Clone/initialize Git repository
- [ ] Copy `.env.example` to `.env` (will be created in Story 1.1)
- [ ] Add API keys to `.env`:
  - `CLAUDE_API_KEY`
  - `SUPABASE_URL`
  - `SUPABASE_ANON_KEY`
  - `SUPABASE_SERVICE_KEY`

---

## **EPIC 1: FOUNDATION & PORTFOLIO BUILDER**
**Time Allocation**: Hours 0-2 (120 minutes)
**Goal**: Establish infrastructure + deliver Portfolio Builder feature

### **Story 1.1: Initialize Project Repository** ✅ READY
**Time**: 15 minutes
**Files to Create**:
- `.gitignore`
- `/backend/main.py`
- `/backend/requirements.txt`
- `/frontend/` (Next.js project)
- `README.md`
- `.env.example`

**Critical Actions**:
- [ ] Run `git init`
- [ ] Create `/backend` and `/frontend` directories
- [ ] Create Python virtual environment: `python -m venv venv`
- [ ] Install backend dependencies: `pip install -r requirements.txt`
- [ ] Install frontend: `npx create-next-app@latest frontend --typescript --tailwind --app`
- [ ] Verify both services start successfully
- [ ] Create initial commit

**Acceptance Verification**:
- [ ] Backend runs on localhost:8000
- [ ] Frontend runs on localhost:3000
- [ ] `.gitignore` excludes `.env`, `node_modules/`, `__pycache__/`, `*.pyc`

---

### **Story 1.2: Configure Supabase CORS** ✅ READY
**Time**: 20 minutes
**Files to Create**:
- `/frontend/lib/supabase.ts`
- `/backend/services/supabase_service.py`

**Critical Actions**:
- [ ] Create Supabase project and Storage bucket `resume-uploads`
- [ ] Create `resume_metadata` table (SQL in Dev Notes)
- [ ] Initialize Supabase client in frontend
- [ ] Initialize Supabase client in backend
- [ ] Configure CORS middleware in FastAPI
- [ ] Create health check endpoint `GET /api/health`
- [ ] Test CORS from frontend (no errors in console)

**Database Schema**:
```sql
CREATE TABLE resume_metadata (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID,
  filename TEXT NOT NULL,
  file_size INTEGER NOT NULL,
  upload_timestamp TIMESTAMP DEFAULT NOW(),
  parsing_status TEXT DEFAULT 'pending'
);
```

**Acceptance Verification**:
- [ ] Frontend can call backend `/api/health` without CORS errors
- [ ] Test file uploads to Supabase Storage
- [ ] `resume_metadata` table exists in Supabase dashboard

---

### **Story 1.3: Build Resume Parser** ✅ READY
**Time**: 25 minutes
**Files to Create**:
- `/backend/services/resume_parser.py`
- `/backend/tests/test_resume_parser.py`
- `/backend/test-data/sample_resume_valid.pdf`
- `/backend/test-data/sample_resume_valid.docx`

**Critical Actions**:
- [ ] Create `parse_resume(file_path: str) -> dict` function
- [ ] Integrate PyPDF2 for PDF parsing
- [ ] Integrate python-docx for DOCX parsing
- [ ] Add python-magic file type validation
- [ ] Return structured JSON (name, email, phone, summary, experience, education, skills, projects)
- [ ] Add error handling with `{"success": false, "error": "..."}`
- [ ] Create unit tests with pytest
- [ ] Add 3 sample test resumes

**Acceptance Verification**:
- [ ] Parses PDF files successfully
- [ ] Parses DOCX files successfully
- [ ] Rejects unsupported formats with clear error
- [ ] Unit tests pass (3 sample resumes)

---

### **Story 1.4: Claude AI Portfolio Generation** ✅ READY
**Time**: 20 minutes
**Files to Create**:
- `/backend/services/ai_service.py`
- `/backend/.cache/` (directory)

**Critical Actions**:
- [ ] Create `generate_portfolio_content(resume_data: dict) -> dict` function
- [ ] Integrate Anthropic Claude SDK
- [ ] **Use exact prompt template from Dev Notes** (critical!)
- [ ] Implement retry logic with exponential backoff (max 3 retries, 1s/2s/4s delays)
- [ ] Validate Claude response contains all required sections
- [ ] Implement development caching (JSON file cache)
- [ ] Add `.cache/` to `.gitignore`

**Prompt Template Location**: See Story 1.4 Dev Notes (complete template provided)

**Acceptance Verification**:
- [ ] Claude generates portfolio content within 10 seconds
- [ ] Response contains: about, projects, skills, experience, contact
- [ ] Cache works (second call faster)
- [ ] Error handling works for invalid API key

---

### **Story 1.5: Portfolio Backend API** ✅ READY (UPDATED)
**Time**: 25 minutes
**Files to Create**:
- `/backend/main.py` (add endpoint)

**Critical Actions**:
- [ ] **Create `portfolios` table** (SQL schema in Dev Notes)
- [ ] Create `POST /api/portfolio/generate` endpoint
- [ ] Accept file + `template_style` parameter ("minimal" or "modern")
- [ ] Validate file type (PDF/DOCX) and size (max 5MB)
- [ ] Upload file to Supabase Storage
- [ ] Call resume parser service
- [ ] Call Claude AI service
- [ ] **Save portfolio to `portfolios` table** (NEW)
- [ ] Return `{"success": true, "portfolio": {...}, "portfolio_id": "uuid", "resume_id": "uuid"}`
- [ ] Implement error handling (400, 413, 500)

**Database Schema** (NEW):
```sql
CREATE TABLE IF NOT EXISTS portfolios (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  resume_id UUID NOT NULL REFERENCES resume_metadata(id) ON DELETE CASCADE,
  template_style TEXT NOT NULL CHECK (template_style IN ('minimal', 'modern')),
  generated_at TIMESTAMP DEFAULT NOW(),
  portfolio_data JSONB NOT NULL,
  download_count INTEGER DEFAULT 0
);
CREATE INDEX idx_portfolios_resume_id ON portfolios(resume_id);
CREATE INDEX idx_portfolios_data ON portfolios USING GIN (portfolio_data);
```

**Acceptance Verification**:
- [ ] Endpoint appears in Swagger docs (localhost:8000/docs)
- [ ] File upload works via Postman
- [ ] Portfolio saved to database
- [ ] Response includes `portfolio_id`

---

### **Story 1.6: Portfolio Frontend UI** ✅ READY (UPDATED)
**Time**: 30 minutes
**Files to Create**:
- `/frontend/app/portfolio/page.tsx`

**Critical Actions**:
- [ ] Create Portfolio Builder page
- [ ] Integrate react-dropzone for file upload
- [ ] Client-side file validation (type + size)
- [ ] Create template selection UI (**2 templates**: minimal, modern)
- [ ] "Generate Portfolio" button sends file + `template_style` to backend
- [ ] Display loading state during AI processing
- [ ] **Store `portfolio_id` from response** (for download)
- [ ] Display success state with portfolio preview
- [ ] Handle error states (400, 413, 500)

**API Call Example** (from Dev Notes):
```typescript
const formData = new FormData();
formData.append('file', selectedFile);
formData.append('template_style', selectedTemplate); // "minimal" or "modern"

const response = await fetch('http://localhost:8000/api/portfolio/generate', {
  method: 'POST',
  body: formData,
});

const data = await response.json();
// Save data.portfolio_id for download in Story 1.7
```

**Acceptance Verification**:
- [ ] File upload works (drag-and-drop + click)
- [ ] Template selection works (2 options)
- [ ] Loading state displays
- [ ] Portfolio preview displays on success
- [ ] Error messages are user-friendly

---

### **Story 1.7: Portfolio HTML Download** ✅ READY (UPDATED)
**Time**: 35 minutes
**Files to Create**:
- `/backend/services/portfolio_template.py`
- `/backend/templates/minimal.html`
- `/backend/templates/modern.html`

**Critical Actions**:
- [ ] Create `generate_html(portfolio_data: dict, template_style: str) -> str` function
- [ ] **Design "minimal" template** (see Dev Notes for design specs)
- [ ] **Design "modern" template** (see Dev Notes for design specs)
- [ ] Integrate Jinja2 template engine
- [ ] Use inline CSS for self-contained HTML
- [ ] Implement ZIP packaging with zipfile module
- [ ] Create `GET /api/portfolio/download/{portfolio_id}` endpoint
- [ ] **Query `portfolios` table to retrieve data** (NEW)
- [ ] Return ZIP file with headers
- [ ] Add download button to frontend (Story 1.6)

**Template Design Specs** (from Dev Notes):
- **Minimal**: Black/white with blue accent (#3B82F6), system fonts, ~200 lines CSS
- **Modern**: Dark mode (#1F2937 bg), gradient accent, Inter font, ~400 lines CSS
- Both: WCAG AA compliant, mobile responsive, print-friendly

**Acceptance Verification**:
- [ ] ZIP downloads from browser
- [ ] ZIP extracts successfully
- [ ] HTML opens in browser with all sections
- [ ] Responsive on mobile
- [ ] Tested on 2+ browsers (Chrome, Firefox)

---

### **Story 1.8: Landing Page** ✅ READY
**Time**: 20 minutes
**Files to Create**:
- `/frontend/app/page.tsx` (edit existing)

**Critical Actions**:
- [ ] Create hero section with value proposition
- [ ] Create 3 feature cards:
  - Portfolio Builder (active, links to `/portfolio`)
  - Mock Interviewer (coming soon badge)
  - Resume Optimizer (coming soon badge)
- [ ] Make responsive (desktop 1440px+, tablet 768px+, mobile 320px+)
- [ ] Apply Tailwind CSS styling (WCAG AA compliant)
- [ ] Add navigation header with platform logo/name
- [ ] Add footer with attribution text
- [ ] Verify page loads in under 2 seconds

**Acceptance Verification**:
- [ ] Landing page displays correctly
- [ ] "Try It Now" button links to `/portfolio`
- [ ] Responsive on all viewport sizes
- [ ] No console errors

---

## **EPIC 2: AI MOCK INTERVIEWER**
**Time Allocation**: Hours 3-4.5 (90 minutes)
**Goal**: Deliver conversational AI Mock Interviewer feature

### **Story 2.1: Interview Question Generation** ✅ READY (UPDATED)
**Time**: 15 minutes
**Files to Create**:
- `/backend/services/interview_service.py`

**Critical Actions**:
- [ ] Create `generate_questions(role: str, industry: str, num_questions: int) -> list` function
- [ ] **Use exact prompt template from Dev Notes** (NEW - critical!)
- [ ] Return list of 5-7 questions with structure: `[{"id": 1, "question": "...", "category": "behavioral|technical|situational"}]`
- [ ] Include mix: 40% behavioral, 40% technical, 20% situational
- [ ] Validate minimum 5 questions returned
- [ ] Add error handling

**Prompt Template Location**: See Story 2.1 Dev Notes (complete template provided)

**Acceptance Verification**:
- [ ] Questions generated for 3 roles (Software Engineer, Sales Rep, Product Manager)
- [ ] Questions are diverse and realistic
- [ ] Response time under 10 seconds

---

### **Story 2.2: Interview Response Evaluation** ✅ READY (UPDATED)
**Time**: 15 minutes
**Files to Create**:
- `/backend/services/interview_service.py` (add function)

**Critical Actions**:
- [ ] Add `evaluate_answer(question: str, user_answer: str, role: str) -> dict` function
- [ ] **Use exact prompt template from Dev Notes** (NEW - critical!)
- [ ] Return feedback: `{"strengths": [...], "improvements": [...], "score": 0-10, "revised_example": "..."}`
- [ ] Handle edge cases: short answers (<20 words), off-topic, "I don't know"
- [ ] Make feedback constructive and encouraging
- [ ] Optional: add caching for development

**Prompt Template Location**: See Story 2.2 Dev Notes (complete template provided)

**Acceptance Verification**:
- [ ] Evaluation works for 5 sample Q&A pairs
- [ ] Feedback is constructive and specific
- [ ] Response time under 5 seconds

---

### **Story 2.3: Interview Backend API** ✅ READY
**Time**: 20 minutes
**Files to Create**:
- `/backend/main.py` (add endpoints)

**Critical Actions**:
- [ ] Create `POST /api/interview/start` endpoint
  - Accept `{"role": "...", "industry": "..."}`
  - Generate questions (call Story 2.1 service)
  - Create session with unique ID
  - Return `{"session_id": "uuid", "questions": [...], "current_question_index": 0}`
- [ ] Create `POST /api/interview/answer` endpoint
  - Accept `{"session_id": "...", "question_id": 1, "answer": "..."}`
  - Evaluate answer (call Story 2.2 service)
  - Return `{"feedback": {...}, "next_question": {...}, "is_complete": false}`
- [ ] Create `GET /api/interview/summary/{session_id}` endpoint
  - Aggregate all feedback
  - Use Claude to generate overall assessment
  - Return summary with scores and recommendations
- [ ] Store sessions in-memory (Python dict for MVP)
- [ ] Add error handling (400, 404)

**Acceptance Verification**:
- [ ] All 3 endpoints work via Postman
- [ ] Session management works
- [ ] Endpoints appear in Swagger docs

---

### **Story 2.4: Interview Chat Interface** ✅ READY
**Time**: 25 minutes
**Files to Create**:
- `/frontend/app/interview/page.tsx`

**Critical Actions**:
- [ ] Create Mock Interviewer page
- [ ] Role/industry selection form (5 roles minimum)
- [ ] "Start Interview" button calls `/api/interview/start`
- [ ] Chat interface (AI questions left, user answers right)
- [ ] Text input area for user answer
- [ ] "Submit Answer" button with loading state
- [ ] Display feedback after each answer (expandable sections)
- [ ] Chat auto-scrolls to latest message
- [ ] "Next Question" button advances to next question
- [ ] Progress counter ("Question 3 of 7")

**Acceptance Verification**:
- [ ] Chat interface works end-to-end
- [ ] Role selection works
- [ ] Questions display correctly
- [ ] Feedback displays after each answer
- [ ] Auto-scroll works

---

### **Story 2.5: Interview Summary** ✅ READY
**Time**: 15 minutes
**Files to Create**:
- `/frontend/app/interview/page.tsx` (add summary view)

**Critical Actions**:
- [ ] Upon completing final question, mark session complete
- [ ] Call `/api/interview/summary/{session_id}` automatically
- [ ] Display overall performance score
- [ ] Display top 3-5 strengths
- [ ] Display top 3-5 development areas
- [ ] Show question-by-question breakdown
- [ ] "Retake Interview" button starts new session
- [ ] Optional: "Download Report" button (PDF export)

**Acceptance Verification**:
- [ ] Summary displays after final question
- [ ] Score and feedback are accurate
- [ ] "Retake Interview" works

---

### **Story 2.6: Interview Landing Navigation** ✅ READY
**Time**: 10 minutes
**Files to Edit**:
- `/frontend/app/page.tsx` (Landing Page from Story 1.8)

**Critical Actions**:
- [ ] Remove "coming soon" badge from Mock Interviewer card
- [ ] Add "Try It Now" button linking to `/interview`
- [ ] Update navigation header to include "Mock Interviewer" link
- [ ] Reorder feature cards (Portfolio Builder 1st, Mock Interviewer 2nd)
- [ ] Add visual indicator ("unique differentiator")
- [ ] Verify responsive layout still works

**Acceptance Verification**:
- [ ] Mock Interviewer accessible from landing page
- [ ] No broken links
- [ ] No console errors

---

## **EPIC 3: RESUME OPTIMIZER & POLISH**
**Time Allocation**: Hours 4.5-6 (90 minutes)
**Goal**: Deliver Resume Optimizer + complete project polish

### **Story 3.1: Resume Analysis Service** ✅ READY (UPDATED)
**Time**: 15 minutes
**Files to Create**:
- `/backend/services/resume_analyzer.py`

**Critical Actions**:
- [ ] Create `analyze_resume(resume_data: dict, job_description: str = None) -> dict` function
- [ ] **Use exact prompt template from Dev Notes** (NEW - critical!)
- [ ] If job_description provided, include keyword gap analysis
- [ ] Return `{"overall_score": 0-100, "ats_score": 0-100, "suggestions": [...]}`
- [ ] Categorize suggestions: ATS Keywords, Action Verbs, Quantification, Formatting, Clarity, Impact
- [ ] Prioritize high/medium/low
- [ ] Include before/after examples

**Prompt Template Location**: See Story 3.1 Dev Notes (complete template provided with job description handling)

**Acceptance Verification**:
- [ ] Analysis works for 3 resumes (strong, average, weak)
- [ ] Suggestions are specific and actionable
- [ ] Response time under 10 seconds

---

### **Story 3.2: Optimizer Backend API** ✅ READY
**Time**: 10 minutes
**Files to Create**:
- `/backend/main.py` (add endpoint)

**Critical Actions**:
- [ ] Create `POST /api/resume/optimize` endpoint
- [ ] Accept file + optional `job_description` text field
- [ ] Reuse file validation from Story 1.5 (DRY principle)
- [ ] Reuse resume parser from Story 1.3
- [ ] Call analysis service from Story 3.1
- [ ] Return `{"success": true, "analysis": {...}, "resume_id": "uuid"}`
- [ ] Add error handling (400, 413, 500)

**Acceptance Verification**:
- [ ] Endpoint works via Postman
- [ ] Works with and without job description
- [ ] Endpoint appears in Swagger docs

---

### **Story 3.3: Optimizer Frontend UI** ✅ READY
**Time**: 25 minutes
**Files to Create**:
- `/frontend/app/optimizer/page.tsx`

**Critical Actions**:
- [ ] Create Resume Optimizer page (two-column layout)
- [ ] Left column: file upload (reuse FileDropzone from Story 1.6)
- [ ] Right column: job description textarea (optional)
- [ ] "Analyze Resume" button triggers upload + analysis
- [ ] Display loading state ("Analyzing your resume...")
- [ ] Results view: overall score + ATS score with progress bars
- [ ] Organize suggestions by category (Accordion or tabs)
- [ ] Display: priority badge, issue, recommendation, before/after example
- [ ] Highlight high-priority suggestions (red/orange border)
- [ ] Optional: "Download Report" button (PDF export)

**Acceptance Verification**:
- [ ] File upload works
- [ ] Job description field works (optional)
- [ ] Analysis results display correctly
- [ ] Priority badges show correctly
- [ ] Responsive layout

---

### **Story 3.4: Optimizer Landing Navigation** ✅ READY
**Time**: 5 minutes
**Files to Edit**:
- `/frontend/app/page.tsx` (Landing Page)

**Critical Actions**:
- [ ] Remove "coming soon" badge from Resume Optimizer card
- [ ] Add "Try It Now" button linking to `/optimizer`
- [ ] Update navigation header to include "Resume Optimizer" link
- [ ] Verify all 3 features now accessible
- [ ] Ensure responsive layout still works

**Acceptance Verification**:
- [ ] All 3 features accessible from landing page
- [ ] No broken links
- [ ] Responsive on all viewports

---

### **Story 3.5: Error Handling & Loading States** ✅ READY
**Time**: 20 minutes
**Files to Create/Edit**:
- `/frontend/app/error.tsx` (global error boundary)
- All API endpoints (update error format)
- All frontend pages (add loading states)

**Critical Actions**:
- [ ] Create global React error boundary
- [ ] Standardize backend error format: `{"success": false, "error": "message", "code": "ERROR_CODE"}`
- [ ] Add user-friendly error messages for common scenarios:
  - File upload failures
  - File too large (5MB)
  - Unsupported format
  - Parsing failures
  - API unavailable
- [ ] Add loading indicators to all AI operations
- [ ] Include estimated time ("typically 20-30 seconds...")
- [ ] Implement automatic retry (1 retry, 2-second delay)
- [ ] Add toast notifications for success
- [ ] Add client-side form validation
- [ ] Eliminate console errors in production build

**Acceptance Verification**:
- [ ] All error states display user-friendly messages
- [ ] All loading states show meaningful text
- [ ] Automatic retry works
- [ ] No console errors in production

---

### **Story 3.6: Security Hardening** ✅ READY
**Time**: 15 minutes
**Files to Edit**:
- `/backend/main.py` (add middleware)

**Critical Actions**:
- [ ] Implement rate limiting: 100 requests/hour per IP (slowapi library)
- [ ] Rate limit exceeded returns 429 status
- [ ] File upload endpoints enforce MIME validation (python-magic, not extensions)
- [ ] File size limits enforced at frontend + backend
- [ ] HTML escaping for XSS prevention in frontend
- [ ] Environment variable validation at startup
- [ ] Supabase Storage bucket configured private access
- [ ] CORS: no wildcard (*) in production (only specified origins)
- [ ] Reject malformed JSON with clear errors
- [ ] Add request logging (timestamp, endpoint, status, IP)

**Acceptance Verification**:
- [ ] Rate limiting works (test with >100 requests)
- [ ] MIME validation prevents fake file extensions
- [ ] Server refuses to start if env vars missing
- [ ] CORS only allows specified origins

---

### **Story 3.7: Documentation & README** ✅ READY
**Time**: 15 minutes
**Files to Create/Edit**:
- `README.md` (root)
- `/backend/README.md`
- `/frontend/README.md`
- `.env.example` (update with descriptions)

**Critical Actions**:
- [ ] Update root README with:
  - Prerequisites (Python 3.10+, Node.js 18+)
  - Step-by-step setup (clone, install, configure .env, run)
  - Commands to run both services
  - Feature descriptions
  - Troubleshooting section
- [ ] Document `.env.example` with descriptions
- [ ] Add inline comments for complex logic
- [ ] Create backend README (architecture decisions, file structure)
- [ ] Create frontend README (component structure)
- [ ] Add 3 sample resumes to `/backend/test-data/`
- [ ] Verify Swagger docs accessible (localhost:8000/docs)

**Target**: 15-minute setup time from README

**Acceptance Verification**:
- [ ] New developer can set up project in 15 minutes
- [ ] All environment variables documented
- [ ] Troubleshooting guide covers common issues

---

### **Story 3.8: Final Polish & Demo** ✅ READY
**Time**: 20 minutes
**Files to Edit**: All UI files for polish

**Critical Actions**:
- [ ] Test all 3 features end-to-end (zero critical bugs)
- [ ] UI polish: consistent spacing, typography, color scheme
- [ ] Landing page: compelling hero copy, clear value proposition
- [ ] All loading/error/success states work correctly
- [ ] Zero console errors in normal operation
- [ ] Mobile responsive testing (tablet + mobile viewports)
- [ ] Record Loom demo video (5-8 minutes):
  - Landing page introduction
  - Portfolio Builder demo
  - Mock Interviewer demo (2-3 questions)
  - Resume Optimizer demo
- [ ] Git cleanup: no `.env` committed, clean history
- [ ] Create Git tag: `v1.0-hackathon-submission`
- [ ] Prepare submission: Loom link + GitHub URL

**Loom Demo Script** (from Dev Notes):
1. 0:00-1:00 - Landing page intro + value prop
2. 1:00-3:00 - Portfolio Builder (upload → generate → download → show HTML)
3. 3:00-5:00 - Mock Interviewer (select role → answer 2-3 questions → summary)
4. 5:00-7:00 - Resume Optimizer (upload + job description → analysis → suggestions)
5. 7:00-8:00 - Wrap-up (tech stack, unique value, next steps)

**Acceptance Verification**:
- [ ] All 3 features work flawlessly
- [ ] Zero critical bugs
- [ ] Loom video recorded and ready
- [ ] Git repository clean
- [ ] Submission ready

---

## **IMPLEMENTATION SEQUENCE**

### **Must Follow This Order**:
1. ✅ **Epic 1** (Stories 1.1 → 1.2 → 1.3/1.4 → 1.5 → 1.6 → 1.7 → 1.8)
2. ✅ **Epic 2** (Stories 2.1 → 2.2 → 2.3 → 2.4 → 2.5 → 2.6)
3. ✅ **Epic 3** (Stories 3.1 → 3.2 → 3.3 → 3.4, then 3.5/3.6 parallel, then 3.7 → 3.8)

**Parallel Opportunities**:
- Stories 1.3 and 1.4 can run in parallel (independent services)
- Stories 3.5 and 3.6 can run in parallel (cross-cutting concerns)

---

## **CRITICAL SUCCESS FACTORS**

### **1. Claude Prompt Templates**
**⚠️ CRITICAL**: Use exact prompt templates from Dev Notes:
- ✅ Story 1.4: Portfolio generation prompt (PROVIDED)
- ✅ Story 2.1: Question generation prompt (PROVIDED - UPDATED)
- ✅ Story 2.2: Answer evaluation prompt (PROVIDED - UPDATED)
- ✅ Story 3.1: Resume analysis prompt (PROVIDED - UPDATED)

**Do NOT** invent your own prompts - hallucination risk!

### **2. Database Schemas**
**⚠️ CRITICAL**: Create database tables as specified:
- ✅ Story 1.2: `resume_metadata` table
- ✅ Story 1.5: `portfolios` table (ADDED)

### **3. Component Reuse**
Reuse these components/services:
- Resume parser (Story 1.3) → used in Stories 1.5, 3.2
- FileDropzone (Story 1.6) → reused in Story 3.3
- File validation (Story 1.5) → reused in Story 3.2
- Supabase clients (Story 1.2) → used everywhere

### **4. Template Selection Flow**
**⚠️ IMPORTANT**: Follow this flow:
1. Story 1.6: User selects template → sends to backend
2. Story 1.5: Backend saves template_style to database
3. Story 1.7: Download retrieves template_style from database

### **5. Testing Checkpoints**
Test after each story completion:
- Story 1.1: Both services start
- Story 1.2: CORS works, database accessible
- Story 1.3: Parser works with sample files
- Story 1.4: Claude generates portfolio
- Story 1.5: API endpoint works via Postman
- Story 1.6: Frontend uploads file, displays result
- Story 1.7: ZIP downloads and HTML works
- Story 1.8: Landing page navigation works
- Epic 2/3: Similar checkpoint testing

---

## **COMMON PITFALLS TO AVOID**

### **Environment Issues**
- ❌ Don't commit `.env` file
- ❌ Don't skip environment variable validation (Story 3.6)
- ✅ Use `.env.example` with placeholder values

### **CORS Issues**
- ❌ Don't use wildcard (`*`) for CORS origins
- ✅ Explicitly list `http://localhost:3000` during development

### **File Upload Issues**
- ❌ Don't validate file type by extension only
- ✅ Use `python-magic` for MIME type validation

### **Prompt Engineering**
- ❌ Don't invent prompts - use exact templates from Dev Notes
- ✅ Copy prompt templates verbatim from story Dev Notes sections

### **Error Handling**
- ❌ Don't show raw error messages to users
- ✅ Map errors to user-friendly messages (Story 3.5)

---

## **QUALITY GATES**

### **Epic 1 Completion Checklist**
- [ ] All 8 stories completed
- [ ] Portfolio Builder works end-to-end
- [ ] Can upload resume → generate → download → view HTML
- [ ] Landing page links to Portfolio Builder
- [ ] Zero critical bugs

### **Epic 2 Completion Checklist**
- [ ] All 6 stories completed
- [ ] Mock Interviewer works end-to-end
- [ ] Can select role → answer questions → receive feedback → view summary
- [ ] Landing page links to Mock Interviewer
- [ ] Zero critical bugs

### **Epic 3 Completion Checklist**
- [ ] All 8 stories completed
- [ ] Resume Optimizer works end-to-end
- [ ] Can upload resume + job description → receive analysis
- [ ] All 3 features accessible from landing page
- [ ] Error handling works across platform
- [ ] Security hardening in place
- [ ] Documentation complete (15-minute setup)
- [ ] Loom demo recorded
- [ ] Git repository clean and tagged
- [ ] Zero critical bugs

---

## **FINAL SUBMISSION CHECKLIST**

### **Code Quality**
- [ ] All 3 features work flawlessly
- [ ] Zero console errors in production
- [ ] Mobile responsive on all pages
- [ ] WCAG AA color contrast compliance
- [ ] No `.env` file in repository
- [ ] Clean Git history

### **Documentation**
- [ ] README.md complete with setup instructions
- [ ] .env.example documented
- [ ] Swagger docs accessible (localhost:8000/docs)
- [ ] Inline comments for complex logic

### **Demo Video**
- [ ] Loom video 5-8 minutes
- [ ] All 3 features demonstrated
- [ ] Clear narration
- [ ] Shows actual working product

### **Submission**
- [ ] Git tag created: `v1.0-hackathon-submission`
- [ ] GitHub repository URL ready
- [ ] Loom video link ready
- [ ] Submission form completed

---

## **SUPPORT & REFERENCES**

### **Story Locations**
All stories: `docs/stories/`
- Epic 1: `1.1.initialize-project-repo.md` through `1.8.landing-page.md`
- Epic 2: `2.1.interview-question-generation.md` through `2.6.interview-landing-navigation.md`
- Epic 3: `3.1.resume-analysis-service.md` through `3.8.final-polish-demo.md`

### **Architecture Docs**
All architecture: `docs/architecture/`
- Tech stack: `tech-stack.md`
- API spec: `api-specification.md`
- Data models: `data-models.md`
- Error handling: `error-handling-strategy.md`
- Security: `security-and-performance.md`
- Testing: `testing-strategy.md`

### **Key Configuration Files**
- Project config: `.bmad-core/core-config.yaml`
- Story template: `.bmad-core/templates/story-tmpl.yaml`

---

## **TIME MANAGEMENT**

| Epic | Stories | Time (min) | Cumulative |
|------|---------|------------|------------|
| Epic 1 | 8 | 120 | 2:00 |
| Epic 2 | 6 | 90 | 3:30 |
| Epic 3 | 8 | 90 | 5:00 |
| **Buffer** | - | 60 | **6:00** |

**Total**: 6 hours (360 minutes)

### **Recommended Breaks**
- After Epic 1 (2 hours): 15-minute break
- After Epic 2 (3.5 hours): 15-minute break
- After Epic 3 (5 hours): Final polish + demo (1 hour)

---

## **SUCCESS METRICS**

### **Must Achieve**
- ✅ All 22 stories completed
- ✅ All 3 features functional
- ✅ Zero critical bugs
- ✅ Loom demo recorded
- ✅ Git repository clean and tagged

### **Stretch Goals**
- 🎯 PDF export for Interview Summary (Story 2.5 AC 8)
- 🎯 PDF export for Resume Optimizer (Story 3.3 AC 10)
- 🎯 Development caching for all AI calls

---

**READY FOR DEVELOPMENT** 🚀

All stories validated. All dependencies resolved. All critical gaps filled.

**Go build something amazing!**
