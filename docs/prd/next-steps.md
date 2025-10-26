# Next Steps

## UX Expert Prompt

Review this PRD and create detailed UX/UI specifications for the AI Career Acceleration Platform. Focus on:

- Detailed wireframes for all 6 core screens (Landing, Portfolio Builder, Mock Interviewer, Resume Optimizer, Loading States, Error States)
- Component library definition (buttons, file upload, chat interface, results display)
- Interaction patterns and micro-interactions
- Responsive breakpoint specifications
- Accessibility implementation details for WCAG AA compliance

Reference the "User Interface Design Goals" section for high-level vision and constraints.

## Architect Prompt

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
