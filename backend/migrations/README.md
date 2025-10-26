# Database Migrations

This directory contains SQL migration scripts for the Supabase PostgreSQL database.

## How to Apply Migrations

### Option 1: Supabase Dashboard (Recommended for MVP)

1. Go to your Supabase project dashboard
2. Navigate to **SQL Editor**
3. Open the migration file (`001_create_tables.sql`)
4. Copy and paste the contents into the SQL Editor
5. Click **Run** to execute

### Option 2: Supabase CLI (For Production)

```bash
# Install Supabase CLI
npm install -g supabase

# Link to your project
supabase link --project-ref your-project-ref

# Apply migrations
supabase db push
```

## Migration Files

- `001_create_tables.sql` - Creates `resume_metadata` and `portfolios` tables with indexes

## Schema Overview

### resume_metadata
Tracks uploaded resume files with parsing status.

### portfolios
Stores generated portfolio data linked to resumes.
