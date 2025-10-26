# Components

## Frontend Components

**NextJS Application (Web Client):**
- Responsibility: User-facing web application delivering UI for all 3 features
- Key Interfaces: Public routes, API client service, Supabase client
- Technology: Next.js 14, React 18, TypeScript, Tailwind CSS

**Shared UI Component Library:**
- Responsibility: Reusable presentational components
- Key Components: FileUpload, LoadingSpinner, ErrorAlert, ScoreDisplay
- Technology: React, shadcn/ui, Radix UI

## Backend Components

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
