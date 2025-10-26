# External APIs

## Anthropic Claude API

**Purpose:** AI-powered content generation and analysis

**Documentation:** https://docs.anthropic.com/claude/reference/messages_post

**Base URL:** `https://api.anthropic.com`

**Authentication:** API key via `x-api-key` header

**Key Endpoints:**
- `POST /v1/messages` - Create message (send prompt, receive AI response)

**Rate Limits:** Pay-per-use model, estimated $0.15-$0.30 for 6-hour sprint

## Supabase API

**Purpose:** Managed PostgreSQL database, authentication, and file storage

**Documentation:** https://supabase.com/docs

**Key Services:**
- Database (PostgreSQL via PostgREST)
- Storage API
- Authentication API

**Rate Limits:** 500MB database, 1GB storage, free tier sufficient for MVP

## SendGrid API (Post-MVP)

**Purpose:** Transactional email delivery

**Rate Limits:** 100 emails/day free tier

## Adzuna API (Post-MVP)

**Purpose:** Job search and listing aggregation

**Rate Limits:** 250 API calls/month free tier

---
