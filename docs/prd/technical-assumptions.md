# Technical Assumptions

## Repository Structure: Monorepo

**Decision:** Single Git repository with `/frontend` and `/backend` directories

**Rationale:**
- Simplifies setup for hackathon judges and future developers (single clone, single README)
- Enables atomic commits across full-stack features (frontend + backend changes committed together)
- Reduces deployment complexity during 6-hour sprint (no multi-repo coordination)
- Post-hackathon, can migrate to polyrepo if independent deployment cycles become necessary

**Implementation:** Root-level package.json for shared tooling, separate package.json in frontend/ and backend/ for dependencies

## Service Architecture: Monolith with Dual Deployment

**Decision:** Monolithic FastAPI backend (all features in single service) + Next.js frontend (separate deployment)

**Rationale:**
- **FastAPI Backend Monolith:** All 3 features (Portfolio, Interviewer, Optimizer) share resume parsing logic and Claude AI integration, making separation premature. Adequate for <1000 users. Faster development than microservices (no inter-service communication overhead).
- **Next.js Frontend:** Separate deployment from backend enables Vercel hosting (optimal for Next.js), while backend can deploy to Railway/Render. API routes in Next.js handle client-side logic only, not AI processing.
- **Critical Trade-off:** Dual deployment adds CORS complexity but leverages Python's resume parsing libraries (PyPDF2, python-docx) which don't have equivalent JavaScript quality. Alternative considered: Next.js API routes only, but parsing quality risk too high for 6-hour sprint.

**Future Scaling Path:** Split AI processing into separate microservice when traffic demands (estimated >5000 MAU)

## Testing Requirements: Unit Tests + Manual E2E for Hackathon

**Decision:** Focused testing strategy optimized for 6-hour timeline

**Testing Pyramid for MVP:**
- **Unit Tests:** Critical business logic only (resume parsing, data structuring, file validation) - target 50%+ coverage for backend services
- **Integration Tests:** SKIP for hackathon sprint (API contract testing can wait until post-hackathon)
- **End-to-End Tests:** Manual testing via Loom demo recording (validates complete user flows without automation overhead)
- **Manual Test Convenience:** Include sample resumes in `/test-data` directory and Postman/Thunder Client collection for API endpoint testing

**Rationale:** Automated E2E testing (Playwright, Cypress) would consume 60-90 minutes of sprint time with diminishing returns for one-time demo. Manual testing during Loom recording proves functionality. Post-hackathon, add integration and E2E tests before public launch.

**Post-Hackathon Enhancement:** Full testing pyramid (unit + integration + E2E) before production deployment

## Additional Technical Assumptions and Requests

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
