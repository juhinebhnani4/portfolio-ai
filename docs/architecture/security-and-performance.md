# Security and Performance

## Security Requirements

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

## Performance Optimization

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
