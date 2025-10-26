# Testing Strategy

## Testing Pyramid

**MVP Strategy:**
- Backend unit tests: 50%+ coverage (pytest)
- Frontend tests: Deferred to post-MVP
- E2E tests: Deferred to post-MVP (manual testing + Loom demo)

**Post-MVP:**
- 70% unit tests
- 20% integration tests
- 10% E2E tests (Playwright)

## Test Tools

- **Frontend:** Vitest + React Testing Library
- **Backend:** pytest + httpx
- **E2E:** Playwright (post-MVP)

---
