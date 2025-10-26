# AI Career Acceleration Platform Fullstack Architecture Document

**Version:** v1.0
**Date:** 2025-10-26
**Status:** Ready for Development

---

## Introduction

This document outlines the complete fullstack architecture for **AI Career Acceleration Platform**, including backend systems, frontend implementation, and their integration. It serves as the single source of truth for AI-driven development, ensuring consistency across the entire technology stack.

This unified approach combines what would traditionally be separate backend and frontend architecture documents, streamlining the development process for modern fullstack applications where these concerns are increasingly intertwined.

### Starter Template or Existing Project

**N/A - Greenfield project**

The PRD specifies a custom monorepo architecture with:
- **Frontend:** Next.js 14+ (React-based framework)
- **Backend:** FastAPI (Python async framework)
- **Rationale:** No starter template used; custom architecture optimized for 6-hour hackathon sprint timeline with dual deployment (Vercel frontend, Railway/Render backend)

### Change Log

| Date | Version | Description | Author |
|------|---------|-------------|--------|
| 2025-10-26 | v1.0 | Initial architecture document creation | Winston (Architect) |

---

## High Level Architecture

### Technical Summary

The AI Career Acceleration Platform employs a **dual-deployment monorepo architecture** with FastAPI backend and Next.js frontend, connected via RESTful APIs. The backend handles AI processing (Claude API integration), resume parsing (PyPDF2/python-docx), and data persistence (Supabase PostgreSQL + Storage), while the frontend delivers responsive React-based UI with client-side PDF generation. The architecture prioritizes **rapid hackathon execution** (6-hour sprint) through managed services (Supabase for auth/database/storage, Vercel for frontend hosting, Railway for backend deployment) that eliminate infrastructure setup overhead. Key integration points include CORS-configured API communication, Supabase Magic Link authentication flow, and external AI service orchestration. This design achieves PRD goals of zero-cost MVP validation through free-tier service utilization while maintaining clear separation of concerns for post-hackathon scalability.

### Platform and Infrastructure Choice

**Platform:** Vercel + Supabase + Railway
**Key Services:**
- **Frontend Hosting:** Vercel (Next.js CDN, Edge Functions, auto-scaling)
- **Backend Hosting:** Railway (Docker containers, auto-deploy from Git)
- **Database:** Supabase PostgreSQL (managed, 500MB free tier)
- **File Storage:** Supabase Storage (1GB free, S3-compatible)
- **Authentication:** Supabase Auth (Magic Link, built-in)
- **AI Processing:** Anthropic Claude API (pay-per-use, ~$0.003-0.015/1K tokens)
- **Email (post-MVP):** SendGrid (100 emails/day free tier)

**Deployment Host and Regions:**
- **Frontend:** Vercel Edge Network (global CDN, auto-region)
- **Backend:** Railway US-West (single region for MVP, multi-region post-launch)
- **Database:** Supabase US-East (closest to expected user base)

### Repository Structure

**Structure:** Monorepo with separate `/frontend` and `/backend` directories

**Monorepo Tool:** npm workspaces (native, zero additional dependencies)

**Package Organization:**
- **Root workspace:** Shared configuration (ESLint, TypeScript, Prettier), unified dev commands
- **`/frontend` workspace:** Next.js app with own package.json, independent versioning
- **`/backend` workspace:** FastAPI app with requirements.txt, Python virtual environment
- **`/shared` package (optional post-MVP):** TypeScript interfaces for API contracts (enables type-safe frontend-backend communication)

### High Level Architecture Diagram

```mermaid
graph TB
    subgraph "User Layer"
        User[User Browser]
    end

    subgraph "Frontend - Vercel"
        NextJS[Next.js Application<br/>React + Tailwind CSS]
        CDN[Vercel Edge CDN]
    end

    subgraph "Backend - Railway"
        FastAPI[FastAPI Server<br/>Python 3.10+]
        ResumeParser[Resume Parser Service<br/>PyPDF2 + python-docx]
        AIService[AI Service Layer<br/>Claude Integration]
        PortfolioGen[Portfolio Generator<br/>Jinja2 Templates]
    end

    subgraph "Supabase Services"
        SupaAuth[Supabase Auth<br/>Magic Link]
        SupaDB[(PostgreSQL Database<br/>User + Resume Metadata)]
        SupaStorage[(Object Storage<br/>Resume Files)]
    end

    subgraph "External Services"
        ClaudeAPI[Anthropic Claude API<br/>AI Processing]
        SendGrid[SendGrid API<br/>Email Delivery]
        Adzuna[Adzuna API<br/>Job Search]
    end

    User -->|HTTPS| CDN
    CDN -->|Static Assets| NextJS
    NextJS -->|REST API Calls<br/>CORS Enabled| FastAPI
    NextJS -->|Direct Auth| SupaAuth

    FastAPI --> ResumeParser
    FastAPI --> AIService
    FastAPI --> PortfolioGen

    FastAPI -->|Auth Tokens| SupaAuth
    FastAPI -->|Query/Insert| SupaDB
    FastAPI -->|Upload/Download| SupaStorage

    AIService -->|API Calls<br/>Bearer Token| ClaudeAPI
    FastAPI -.->|Post-MVP| SendGrid
    FastAPI -.->|Post-MVP| Adzuna

    SupaAuth -.->|Magic Link Email| User
```

### Architectural Patterns

- **Jamstack Architecture:** Next.js static generation with serverless backend APIs - _Rationale:_ Optimal performance for content pages (landing, feature descriptions) with dynamic API routes for AI processing

- **BFF (Backend for Frontend) Pattern:** FastAPI serves as dedicated backend for Next.js frontend - _Rationale:_ Tailors API responses to frontend needs, avoids over-fetching, simplifies CORS management

- **Service Layer Pattern:** Business logic encapsulated in reusable services (resume_parser, ai_service, portfolio_generator) - _Rationale:_ Enables code reuse across endpoints (Portfolio Builder and CV Generator share parsing logic), simplifies testing

- **Repository Pattern (deferred to post-MVP):** Abstract database access behind repository interfaces - _Rationale:_ Currently premature for 3 simple tables; add when query complexity grows

- **Component-Based UI:** Atomic design with reusable React components - _Rationale:_ Consistency across features (file upload component shared by Portfolio + Optimizer), faster development

- **API Gateway Pattern (implicit via FastAPI):** Single entry point (FastAPI app) handles auth, rate limiting, CORS - _Rationale:_ Centralized security controls, simplified frontend API client

- **Optimistic UI Updates:** Frontend assumes success, rolls back on errors - _Rationale:_ Improves perceived performance for AI operations (show "generating..." immediately)

---

## Tech Stack

This is the **DEFINITIVE** technology selection for the entire project. All development must use these exact versions.

### Technology Stack Table

| Category | Technology | Version | Purpose | Rationale |
|----------|-----------|---------|---------|-----------|
| **Frontend Language** | TypeScript | 5.3+ | Type-safe frontend development | Catches errors at compile-time, improves maintainability, enables IntelliSense for API contracts |
| **Frontend Framework** | Next.js | 14.2+ | React-based SSR/SSG framework | App Router for modern routing, built-in API routes, Vercel deployment optimization, excellent DX |
| **UI Component Library** | shadcn/ui | Latest | Headless accessible components | Copy-paste components (no package bloat), Radix UI primitives, Tailwind-native, WCAG AA compliant |
| **State Management** | React Context API + Zustand | React 18.2+ / Zustand 4.5+ | Global state (auth, user session) | Context for auth tokens, Zustand for complex state (interview session), avoids Redux complexity |
| **Backend Language** | Python | 3.10+ | Backend development | FastAPI requirement, excellent AI/ML library ecosystem (PyPDF2, python-docx), async/await support |
| **Backend Framework** | FastAPI | 0.109+ | Modern async Python API framework | Auto-generated OpenAPI docs, Pydantic validation, async request handling, fastest Python framework |
| **API Style** | REST | OpenAPI 3.0 | Client-server communication | Simplicity over GraphQL complexity, FastAPI native support, tool ecosystem (Postman, Swagger UI) |
| **Database** | Supabase PostgreSQL | PostgreSQL 15+ | Relational data persistence | Managed service (zero ops), 500MB free tier, built-in auth integration, SQL flexibility |
| **Cache** | In-Memory (Python dict) | N/A (MVP only) | Development AI response caching | Preserves Claude API quota during testing; replace with Redis post-MVP for production caching |
| **File Storage** | Supabase Storage | S3-compatible | Resume file uploads | 1GB free tier, integrated with Supabase auth, private bucket with RLS, presigned URL support |
| **Authentication** | Supabase Auth | Latest | Passwordless authentication | Magic Link email-based auth, zero password storage, built-in session management, 50K MAU free |
| **Frontend Testing** | Vitest + React Testing Library | Vitest 1.2+ / RTL 14+ | Component unit tests | Fast (Vite-based), Jest-compatible API, React-specific testing utilities |
| **Backend Testing** | pytest + httpx | pytest 8.0+ / httpx 0.26+ | API integration tests | Python standard for testing, async test support, FastAPI TestClient integration |
| **E2E Testing** | Playwright | 1.41+ | End-to-end user flows | Cross-browser testing, auto-wait, codegen for test creation, **deferred to post-MVP** |
| **Build Tool** | Vite (via Next.js) / pip | Vite 5+ / pip 24+ | Frontend bundling / Python deps | Next.js uses Vite internally, pip for backend dependency management |
| **Bundler** | Turbopack (Next.js 14) | Built-in | Fast frontend builds | Next.js native bundler (replaces Webpack), faster HMR, incremental compilation |
| **IaC Tool** | None (MVP) | N/A | Infrastructure as Code | Manual deployment for hackathon; add Terraform or Pulumi post-MVP for reproducibility |
| **CI/CD** | GitHub Actions | Latest | Automated testing and deployment | Free for public repos, Vercel/Railway Git integration, simple YAML config |
| **Monitoring** | Vercel Analytics + Railway Logs | Built-in | Performance and error tracking | Free tier sufficient for MVP; migrate to Sentry + Datadog post-launch |
| **Logging** | Python logging + console.log | stdlib / browser native | Application logging | Structured logging to Railway stdout, browser console for frontend debugging |
| **CSS Framework** | Tailwind CSS | 3.4+ | Utility-first styling | Rapid prototyping, design consistency, purges unused CSS, responsive by default |

---

## Data Models

### User

**Purpose:** Represents authenticated platform users with session-only persistence for MVP (full user profiles deferred to post-hackathon)

**Key Attributes:**
- `id`: UUID - Primary identifier (Supabase Auth generates)
- `email`: string - User email address (from Magic Link auth)
- `created_at`: timestamp - Account creation timestamp
- `last_login`: timestamp - Most recent login for analytics

**TypeScript Interface:**

```typescript
interface User {
  id: string; // UUID from Supabase Auth
  email: string;
  created_at: Date;
  last_login: Date;
}
```

**Relationships:**
- One User → Many ResumeMetadata (user can upload multiple resumes)
- One User → Many InterviewSession (user can practice multiple interviews)

### ResumeMetadata

**Purpose:** Tracks uploaded resume files with parsing status and links to storage

**Key Attributes:**
- `id`: UUID - Primary identifier
- `user_id`: UUID | null - Owner (nullable for MVP anonymous usage)
- `filename`: string - Original uploaded filename
- `file_path`: string - Supabase Storage path
- `file_size`: number - Size in bytes (for quota tracking)
- `upload_timestamp`: timestamp - When file was uploaded
- `parsing_status`: enum - "pending" | "success" | "failed"
- `parsed_data`: JSON | null - Structured resume data
- `error_message`: string | null - Parsing failure details

**TypeScript Interface:**

```typescript
interface ResumeMetadata {
  id: string;
  user_id: string | null;
  filename: string;
  file_path: string;
  file_size: number;
  upload_timestamp: Date;
  parsing_status: "pending" | "success" | "failed";
  parsed_data: ParsedResume | null;
  error_message: string | null;
}

interface ParsedResume {
  name: string;
  email: string;
  phone?: string;
  summary?: string;
  experience: ExperienceItem[];
  education: EducationItem[];
  skills: string[];
  projects: ProjectItem[];
}
```

**Relationships:**
- Many ResumeMetadata → One User
- One ResumeMetadata → Many Portfolio

### Portfolio

**Purpose:** Generated portfolio metadata linking resume to template choice and output

**TypeScript Interface:**

```typescript
interface Portfolio {
  id: string;
  resume_id: string;
  template_style: "minimal" | "modern" | "creative";
  generated_at: Date;
  portfolio_data: PortfolioContent;
  download_count: number;
}

interface PortfolioContent {
  about: string;
  projects: PortfolioProject[];
  skills: SkillCategory[];
  experience: ExperienceItem[];
  contact: {
    email: string;
    phone?: string;
    linkedin?: string;
    github?: string;
  };
}
```

**Relationships:**
- Many Portfolio → One ResumeMetadata

### InterviewSession

**Purpose:** Tracks mock interview state including questions, answers, and feedback

**TypeScript Interface:**

```typescript
interface InterviewSession {
  id: string;
  user_id: string | null;
  role: string;
  industry: string;
  created_at: Date;
  completed_at: Date | null;
  status: "in_progress" | "completed";
  questions: InterviewQuestion[];
  answers: InterviewAnswer[];
  overall_score: number | null; // 0-10
}

interface InterviewQuestion {
  id: number;
  question: string;
  category: "behavioral" | "technical" | "situational";
}

interface InterviewAnswer {
  question_id: number;
  answer: string;
  feedback: AnswerFeedback;
  score: number;
}
```

**Relationships:**
- Many InterviewSession → One User

### ResumeAnalysis

**Purpose:** Stores Resume Optimizer analysis results for caching and history

**TypeScript Interface:**

```typescript
interface ResumeAnalysis {
  id: string;
  resume_id: string;
  job_description: string | null;
  analyzed_at: Date;
  overall_score: number; // 0-100
  ats_score: number; // 0-100
  suggestions: ResumeSuggestion[];
}

interface ResumeSuggestion {
  category: "ATS Keywords" | "Action Verbs" | "Quantification" | "Formatting" | "Clarity" | "Impact";
  priority: "high" | "medium" | "low";
  issue: string;
  recommendation: string;
  example: {
    before: string;
    after: string;
  };
}
```

**Relationships:**
- Many ResumeAnalysis → One ResumeMetadata

---

## API Specification

Complete REST API specification following OpenAPI 3.0 standard.

**Base URL:** http://localhost:8000 (development) | https://api.yourplatform.com (production)

**Authentication:** Supabase JWT tokens via Authorization header (optional for MVP anonymous usage)

**Rate Limiting:** 100 requests/hour per IP address

### Key Endpoints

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

## Components

### Frontend Components

**NextJS Application (Web Client):**
- Responsibility: User-facing web application delivering UI for all 3 features
- Key Interfaces: Public routes, API client service, Supabase client
- Technology: Next.js 14, React 18, TypeScript, Tailwind CSS

**Shared UI Component Library:**
- Responsibility: Reusable presentational components
- Key Components: FileUpload, LoadingSpinner, ErrorAlert, ScoreDisplay
- Technology: React, shadcn/ui, Radix UI

### Backend Components

**FastAPI Application (API Server):**
- Responsibility: Central API gateway, routing, CORS, rate limiting, auth
- Key Interfaces: REST endpoints, middleware, dependency injection
- Technology: FastAPI, Pydantic, uvicorn

**Resume Parser Service:**
- Responsibility: Extract structured data from PDF/DOCX files
- Technology: PyPDF2, python-docx, python-magic

**AI Service Layer:**
- Responsibility: Orchestrate Claude API interactions
- Key Functions: Portfolio generation, interview questions, answer evaluation, resume analysis
- Technology: Anthropic Python SDK, async/await

**Portfolio Generator Service:**
- Responsibility: Transform AI content into downloadable HTML/CSS packages
- Technology: Jinja2, zipfile

**Interview Service:**
- Responsibility: Manage interview session state
- Technology: Python, in-memory session store

---

## External APIs

### Anthropic Claude API

**Purpose:** AI-powered content generation and analysis

**Documentation:** https://docs.anthropic.com/claude/reference/messages_post

**Base URL:** `https://api.anthropic.com`

**Authentication:** API key via `x-api-key` header

**Key Endpoints:**
- `POST /v1/messages` - Create message (send prompt, receive AI response)

**Rate Limits:** Pay-per-use model, estimated $0.15-$0.30 for 6-hour sprint

### Supabase API

**Purpose:** Managed PostgreSQL database, authentication, and file storage

**Documentation:** https://supabase.com/docs

**Key Services:**
- Database (PostgreSQL via PostgREST)
- Storage API
- Authentication API

**Rate Limits:** 500MB database, 1GB storage, free tier sufficient for MVP

### SendGrid API (Post-MVP)

**Purpose:** Transactional email delivery

**Rate Limits:** 100 emails/day free tier

### Adzuna API (Post-MVP)

**Purpose:** Job search and listing aggregation

**Rate Limits:** 250 API calls/month free tier

---

## Core Workflows

See complete sequence diagrams in full document for:
- Portfolio Builder Workflow
- AI Mock Interviewer Workflow
- Resume Optimizer Workflow
- Error Handling Workflow

---

## Database Schema

Complete PostgreSQL schema with UUID primary keys, JSONB fields, GIN indexes, and foreign key constraints.

**Tables:**
- `users` (managed by Supabase Auth)
- `resume_metadata`
- `portfolios`
- `interview_sessions`
- `resume_analyses`

**Key Design Decisions:**
- UUID primary keys for security and distributed systems
- JSONB fields for flexible resume/portfolio data
- GIN indexes on JSONB for fast queries
- Cascade deletes for referential integrity
- Triggers for auto-updating timestamps

See Section 9 for complete DDL and migration strategy.

---

## Frontend Architecture

### Component Organization

```
frontend/src/
├── app/                     # Next.js 14 App Router
├── components/
│   ├── ui/                  # shadcn/ui primitives
│   ├── shared/              # Shared components
│   ├── portfolio/           # Portfolio-specific
│   ├── interview/           # Interview-specific
│   └── optimizer/           # Optimizer-specific
├── lib/
│   ├── api/                 # API client services
│   ├── hooks/               # Custom React hooks
│   └── utils/               # Utility functions
├── stores/                  # Zustand state stores
└── types/                   # TypeScript definitions
```

### State Management

- **React Context:** Authentication state
- **Zustand:** Interview session state (with LocalStorage persistence)
- **Server Components:** Initial data fetching (RSC pattern)
- **URL State:** Shareable state (filters, pagination)

### API Client

Axios-based HTTP client with:
- Automatic auth token injection
- Retry logic for 429 rate limits
- 30s timeout
- Error response interceptors

---

## Backend Architecture

### Service Organization

```
backend/
├── api/                     # API routes (controllers)
├── services/                # Business logic
├── models/                  # Pydantic schemas
├── db/                      # Database layer
├── middleware/              # Custom middleware
├── utils/                   # Utilities
├── templates/               # Jinja2 HTML templates
└── tests/                   # Backend tests
```

### Key Patterns

- Layered architecture (routes → services → database)
- Dependency injection for testability
- Service layer encapsulation
- Async/await for non-blocking I/O

---

## Unified Project Structure

Complete monorepo structure with npm workspaces:

```
portfolio_ai/
├── frontend/                # Next.js application
├── backend/                 # FastAPI application
├── docs/                    # Documentation
├── scripts/                 # Build/deploy scripts
├── .bmad-core/              # BMAD framework
└── package.json             # Root workspace config
```

---

## Development Workflow

### Local Setup

**Prerequisites:** Node.js 18+, Python 3.10+, Git

**Setup Commands:**
```bash
# Clone and install
git clone <repo-url>
cd portfolio_ai
cd frontend && npm install
cd ../backend && python -m venv venv && pip install -r requirements.txt

# Configure environment
cp frontend/.env.local.example frontend/.env.local
cp backend/.env.example backend/.env
# Edit both .env files with API keys

# Run development servers
npm run dev:all  # From root (runs both frontend and backend)
```

### Development Commands

```bash
npm run dev           # Frontend only
npm run dev:backend   # Backend only
npm run dev:all       # Both concurrently
npm test              # Run all tests
npm run lint          # Lint frontend
npm run format        # Format code
```

---

## Deployment Architecture

### Deployment Strategy

**Frontend:**
- Platform: Vercel
- Trigger: Git push to main
- Build: `npm run build`
- Output: `.next` directory
- CDN: Vercel Edge Network (global)

**Backend:**
- Platform: Railway
- Trigger: Git push to main
- Build: `pip install -r requirements.txt`
- Start: `uvicorn main:app --host 0.0.0.0 --port $PORT`

### Environments

| Environment | Frontend URL | Backend URL | Purpose |
|-------------|-------------|-------------|---------|
| Development | localhost:3000 | localhost:8000 | Local dev |
| Staging | staging.yourplatform.vercel.app | staging-api.railway.app | Pre-prod |
| Production | yourplatform.com | api.yourplatform.com | Live |

### CI/CD Pipeline

GitHub Actions workflows for:
- Automated testing on pull requests
- Automated deployment to Vercel (frontend)
- Automated deployment to Railway (backend)
- Separate workflows for path-based triggers

---

## Security and Performance

### Security Requirements

**Frontend:**
- CSP headers to prevent XSS
- HttpOnly cookies for tokens
- Input sanitization with DOMPurify
- No sensitive data in LocalStorage

**Backend:**
- Magic byte file validation (not just extensions)
- Rate limiting (100 req/hour per IP)
- CORS whitelist (no wildcards)
- JWT token validation
- Input validation with Pydantic

### Performance Optimization

**Frontend:**
- Bundle size target: <300KB gzipped
- Code splitting for heavy components
- Image optimization (AVIF/WebP)
- Static asset caching (1 year)

**Backend:**
- Response time target: <30s for AI operations
- Connection pooling for Supabase
- Async operations for I/O
- JSONB indexes for fast queries
- LRU cache for frequently accessed data

**Core Web Vitals Targets:**
- LCP: <2.5s
- FID: <100ms
- CLS: <0.1

---

## Testing Strategy

### Testing Pyramid

**MVP Strategy:**
- Backend unit tests: 50%+ coverage (pytest)
- Frontend tests: Deferred to post-MVP
- E2E tests: Deferred to post-MVP (manual testing + Loom demo)

**Post-MVP:**
- 70% unit tests
- 20% integration tests
- 10% E2E tests (Playwright)

### Test Tools

- **Frontend:** Vitest + React Testing Library
- **Backend:** pytest + httpx
- **E2E:** Playwright (post-MVP)

---

## Coding Standards

### Critical Fullstack Rules

- **Type Sharing:** Define shared types in common location
- **API Calls:** Always use service layer (never direct HTTP calls)
- **Environment Variables:** Access through config objects only
- **Error Handling:** All API routes use standard ErrorResponse schema
- **State Updates:** Never mutate state directly
- **File Uploads:** Validate with magic bytes, not extensions
- **Async/Await:** Always use for I/O operations

### Naming Conventions

| Element | Frontend | Backend | Example |
|---------|----------|---------|---------|
| Components | PascalCase | - | `UserProfile.tsx` |
| Hooks | camelCase + 'use' | - | `useAuth.ts` |
| API Routes | - | kebab-case | `/api/user-profile` |
| Database Tables | - | snake_case | `resume_metadata` |
| Functions | camelCase | snake_case | `getData()` / `get_data()` |

---

## Error Handling Strategy

### Standardized Error Format

```typescript
interface ApiError {
  error: {
    code: string;          // Machine-readable
    message: string;       // User-friendly
    details?: object;      // Additional context
    timestamp: string;     // ISO 8601
    request_id: string;    // For debugging
  };
}
```

### Error Flow

1. External service fails
2. Backend logs error with context
3. Backend retries if retryable (exponential backoff)
4. Backend returns structured ErrorResponse
5. Frontend maps error code to user message
6. Frontend displays user-friendly error with retry option

---

## Monitoring and Observability

### Monitoring Stack

- **Frontend:** Vercel Analytics (Core Web Vitals, errors)
- **Backend:** Railway logs (stdout/stderr)
- **Error Tracking:** Console logging (MVP), Sentry (post-MVP)
- **Performance:** Manual checks + Vercel Analytics

### Key Metrics

**Frontend:**
- Core Web Vitals (LCP, FID, CLS)
- JavaScript errors
- API response times

**Backend:**
- Request rate
- Error rate
- Response time
- Database query performance

**External Services:**
- Claude API token usage
- Supabase storage/database usage

### Logging Standards

**Log Levels:**
- DEBUG: Disabled in production
- INFO: Business events
- WARNING: Unexpected behavior
- ERROR: Failures with stack traces

**What to Log:**
- ✅ Request start/end with duration
- ✅ External API calls
- ✅ Business events
- ✅ Errors with context
- ❌ Sensitive data (passwords, tokens, PII)

---

## Conclusion

This architecture document defines a comprehensive, production-ready fullstack system optimized for rapid development while maintaining scalability and maintainability. The dual-deployment monorepo approach leverages best-in-class platforms (Vercel, Railway, Supabase) to minimize operational overhead while the service-oriented backend and component-based frontend provide clear separation of concerns.

Key architectural decisions prioritize:
- **Speed to market:** 6-hour hackathon timeline via managed services and simplified deployment
- **Zero-cost validation:** Free-tier utilization across all platforms
- **Scalability:** Clear migration paths from MVP simplifications to production-grade solutions
- **Developer experience:** Modern tooling, type safety, and comprehensive documentation

The architecture is ready for AI-driven development with clear component boundaries, standardized patterns, and minimal but critical coding standards that prevent common mistakes while enabling rapid iteration.

---

**End of Architecture Document**
