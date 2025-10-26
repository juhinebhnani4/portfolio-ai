# Requirements

## Functional Requirements

**FR1:** The system shall allow users to upload resume files in PDF or DOCX format with a maximum size limit of 5MB

**FR2:** The Portfolio Builder shall parse uploaded resume data and extract structured information (name, contact, experience, projects, skills, education)

**FR3:** The Portfolio Builder shall use Claude AI to generate professional portfolio websites with at least 2-3 template style options (minimal, modern, creative)

**FR4:** The Portfolio Builder shall package generated portfolios as downloadable ZIP files containing HTML/CSS assets

**FR5:** The AI Mock Interviewer shall allow users to select job role/industry from a predefined list

**FR6:** The AI Mock Interviewer shall generate 5-7 role-specific interview questions using Claude AI

**FR7:** The AI Mock Interviewer shall provide a real-time chat interface for users to submit answers to interview questions

**FR8:** The AI Mock Interviewer shall analyze user responses and provide actionable feedback on strengths and areas for improvement

**FR9:** The AI Mock Interviewer shall generate a final performance summary with overall assessment upon interview completion

**FR10:** The Resume Optimizer shall accept uploaded resumes with optional job description text input

**FR11:** The Resume Optimizer shall analyze resumes for ATS compatibility, action verbs, quantifiable achievements, and formatting issues using Claude AI

**FR12:** The Resume Optimizer shall return a prioritized list of 5-10 specific, actionable improvement suggestions

**FR13:** The Resume Optimizer shall provide before/after examples for key suggestions

**FR14:** The system shall use Supabase Magic Link for passwordless email-based authentication

**FR15:** The system shall store uploaded resume files in Supabase Storage with private access controls

**FR16:** The system shall maintain user session state across all features within a single session

**FR17:** The system shall validate file types (PDF, DOCX only) and enforce size limits before upload

**FR18:** The system shall provide clear error messages for failed uploads, parsing failures, or API errors

**FR19:** The system shall display loading states and progress indicators during AI processing operations

**FR20:** The system shall implement file type detection to prevent unsupported format uploads

## Non-Functional Requirements

**NFR1:** Claude API usage must stay under 50% of estimated token quota (targeting <50K tokens during 6-hour development sprint)

**NFR2:** Supabase storage utilization must remain under 250MB during hackathon development and testing phase

**NFR3:** Portfolio generation shall complete within 30 seconds from upload to downloadable ZIP availability

**NFR4:** AI Mock Interviewer responses shall return within 5 seconds per question/answer exchange

**NFR5:** Resume Optimizer analysis shall complete within 10 seconds of file upload

**NFR6:** The application shall support modern browsers (Chrome 90+, Firefox 88+, Safari 14+, Edge 90+) without IE11 compatibility

**NFR7:** The frontend shall be responsive and functional on desktop, tablet, and mobile devices

**NFR8:** Page load time shall be under 3 seconds on standard broadband connections

**NFR9:** The system shall handle up to 50 concurrent users during hackathon demo phase without degradation

**NFR10:** All API calls shall implement retry logic with exponential backoff for transient failures

**NFR11:** The application shall implement basic rate limiting (100 requests per hour per IP) to prevent abuse

**NFR12:** All API keys and sensitive credentials must be stored in environment variables and never committed to version control

**NFR13:** The codebase shall include a README with setup instructions enabling reproduction on another developer's machine within 15 minutes

**NFR14:** The system shall implement graceful error handling without exposing internal implementation details to users

**NFR15:** For hackathon submission, the application must be demonstrable via localhost with Loom video recording (production deployment optional)

---
