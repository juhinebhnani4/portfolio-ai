# High Level Architecture

## Technical Summary

The AI Career Acceleration Platform employs a **dual-deployment monorepo architecture** with FastAPI backend and Next.js frontend, connected via RESTful APIs. The backend handles AI processing (Claude API integration), resume parsing (PyPDF2/python-docx), and data persistence (Supabase PostgreSQL + Storage), while the frontend delivers responsive React-based UI with client-side PDF generation. The architecture prioritizes **rapid hackathon execution** (6-hour sprint) through managed services (Supabase for auth/database/storage, Vercel for frontend hosting, Railway for backend deployment) that eliminate infrastructure setup overhead. Key integration points include CORS-configured API communication, Supabase Magic Link authentication flow, and external AI service orchestration. This design achieves PRD goals of zero-cost MVP validation through free-tier service utilization while maintaining clear separation of concerns for post-hackathon scalability.

## Platform and Infrastructure Choice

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

## Repository Structure

**Structure:** Monorepo with separate `/frontend` and `/backend` directories

**Monorepo Tool:** npm workspaces (native, zero additional dependencies)

**Package Organization:**
- **Root workspace:** Shared configuration (ESLint, TypeScript, Prettier), unified dev commands
- **`/frontend` workspace:** Next.js app with own package.json, independent versioning
- **`/backend` workspace:** FastAPI app with requirements.txt, Python virtual environment
- **`/shared` package (optional post-MVP):** TypeScript interfaces for API contracts (enables type-safe frontend-backend communication)

## High Level Architecture Diagram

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

## Architectural Patterns

- **Jamstack Architecture:** Next.js static generation with serverless backend APIs - _Rationale:_ Optimal performance for content pages (landing, feature descriptions) with dynamic API routes for AI processing

- **BFF (Backend for Frontend) Pattern:** FastAPI serves as dedicated backend for Next.js frontend - _Rationale:_ Tailors API responses to frontend needs, avoids over-fetching, simplifies CORS management

- **Service Layer Pattern:** Business logic encapsulated in reusable services (resume_parser, ai_service, portfolio_generator) - _Rationale:_ Enables code reuse across endpoints (Portfolio Builder and CV Generator share parsing logic), simplifies testing

- **Repository Pattern (deferred to post-MVP):** Abstract database access behind repository interfaces - _Rationale:_ Currently premature for 3 simple tables; add when query complexity grows

- **Component-Based UI:** Atomic design with reusable React components - _Rationale:_ Consistency across features (file upload component shared by Portfolio + Optimizer), faster development

- **API Gateway Pattern (implicit via FastAPI):** Single entry point (FastAPI app) handles auth, rate limiting, CORS - _Rationale:_ Centralized security controls, simplified frontend API client

- **Optimistic UI Updates:** Frontend assumes success, rolls back on errors - _Rationale:_ Improves perceived performance for AI operations (show "generating..." immediately)

---
