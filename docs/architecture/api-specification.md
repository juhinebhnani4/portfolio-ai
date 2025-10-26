# API Specification

Complete REST API specification following OpenAPI 3.0 standard.

**Base URL:** http://localhost:8000 (development) | https://api.yourplatform.com (production)

**Authentication:** Supabase JWT tokens via Authorization header (optional for MVP anonymous usage)

**Rate Limiting:** 100 requests/hour per IP address

## Key Endpoints

**Portfolio Builder:**
- `POST /api/portfolio/generate` - Generate portfolio from uploaded resume
- `GET /api/portfolio/download/{portfolio_id}` - Download portfolio as ZIP file

**Mock Interviewer:**
- `POST /api/interview/start` - Start new mock interview session
- `POST /api/interview/answer` - Submit answer to interview question
- `GET /api/interview/summary/{session_id}` - Get interview performance summary

**Resume Optimizer:**
- `POST /api/resume/optimize` - Analyze resume and provide optimization suggestions

**Health Check:**
- `GET /api/health` - Verify API server is running

For complete API specification with request/response schemas, see the OpenAPI 3.0 specification in Section 5 of the full document.

---
