# Database Schema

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
