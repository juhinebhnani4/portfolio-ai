# Tech Stack

This is the **DEFINITIVE** technology selection for the entire project. All development must use these exact versions.

## Technology Stack Table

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
