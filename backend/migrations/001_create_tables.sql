-- Migration: Create resume_metadata and portfolios tables
-- Story: 1.2 - Configure Supabase Integration and CORS
-- Created: 2025-10-26

-- Table for tracking uploaded resumes
CREATE TABLE IF NOT EXISTS resume_metadata (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  user_id UUID,
  filename TEXT NOT NULL,
  file_size INTEGER NOT NULL,
  upload_timestamp TIMESTAMP DEFAULT NOW(),
  parsing_status TEXT DEFAULT 'pending'
);

-- Table for storing generated portfolios (used in Story 1.5)
CREATE TABLE IF NOT EXISTS portfolios (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  resume_id UUID NOT NULL REFERENCES resume_metadata(id) ON DELETE CASCADE,
  template_style TEXT NOT NULL CHECK (template_style IN ('minimal', 'modern')),
  generated_at TIMESTAMP DEFAULT NOW(),
  portfolio_data JSONB NOT NULL,
  download_count INTEGER DEFAULT 0
);

-- Indexes for performance
CREATE INDEX IF NOT EXISTS idx_portfolios_resume_id ON portfolios(resume_id);
CREATE INDEX IF NOT EXISTS idx_portfolios_data ON portfolios USING GIN (portfolio_data);

-- Comments for documentation
COMMENT ON TABLE resume_metadata IS 'Stores metadata for uploaded resume files';
COMMENT ON TABLE portfolios IS 'Stores generated portfolio data and analytics';
COMMENT ON COLUMN resume_metadata.parsing_status IS 'Status: pending, processing, completed, failed';
COMMENT ON COLUMN portfolios.template_style IS 'Portfolio template: minimal or modern';
