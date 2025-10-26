# Monitoring and Observability

## Monitoring Stack

- **Frontend:** Vercel Analytics (Core Web Vitals, errors)
- **Backend:** Railway logs (stdout/stderr)
- **Error Tracking:** Console logging (MVP), Sentry (post-MVP)
- **Performance:** Manual checks + Vercel Analytics

## Key Metrics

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

## Logging Standards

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
