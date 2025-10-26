# Data Models

## User

**Purpose:** Represents authenticated platform users with session-only persistence for MVP (full user profiles deferred to post-hackathon)

**Key Attributes:**
- `id`: UUID - Primary identifier (Supabase Auth generates)
- `email`: string - User email address (from Magic Link auth)
- `created_at`: timestamp - Account creation timestamp
- `last_login`: timestamp - Most recent login for analytics

**TypeScript Interface:**

```typescript
interface User {
  id: string; // UUID from Supabase Auth
  email: string;
  created_at: Date;
  last_login: Date;
}
```

**Relationships:**
- One User → Many ResumeMetadata (user can upload multiple resumes)
- One User → Many InterviewSession (user can practice multiple interviews)

## ResumeMetadata

**Purpose:** Tracks uploaded resume files with parsing status and links to storage

**Key Attributes:**
- `id`: UUID - Primary identifier
- `user_id`: UUID | null - Owner (nullable for MVP anonymous usage)
- `filename`: string - Original uploaded filename
- `file_path`: string - Supabase Storage path
- `file_size`: number - Size in bytes (for quota tracking)
- `upload_timestamp`: timestamp - When file was uploaded
- `parsing_status`: enum - "pending" | "success" | "failed"
- `parsed_data`: JSON | null - Structured resume data
- `error_message`: string | null - Parsing failure details

**TypeScript Interface:**

```typescript
interface ResumeMetadata {
  id: string;
  user_id: string | null;
  filename: string;
  file_path: string;
  file_size: number;
  upload_timestamp: Date;
  parsing_status: "pending" | "success" | "failed";
  parsed_data: ParsedResume | null;
  error_message: string | null;
}

interface ParsedResume {
  name: string;
  email: string;
  phone?: string;
  summary?: string;
  experience: ExperienceItem[];
  education: EducationItem[];
  skills: string[];
  projects: ProjectItem[];
}
```

**Relationships:**
- Many ResumeMetadata → One User
- One ResumeMetadata → Many Portfolio

## Portfolio

**Purpose:** Generated portfolio metadata linking resume to template choice and output

**TypeScript Interface:**

```typescript
interface Portfolio {
  id: string;
  resume_id: string;
  template_style: "minimal" | "modern" | "creative";
  generated_at: Date;
  portfolio_data: PortfolioContent;
  download_count: number;
}

interface PortfolioContent {
  about: string;
  projects: PortfolioProject[];
  skills: SkillCategory[];
  experience: ExperienceItem[];
  contact: {
    email: string;
    phone?: string;
    linkedin?: string;
    github?: string;
  };
}
```

**Relationships:**
- Many Portfolio → One ResumeMetadata

## InterviewSession

**Purpose:** Tracks mock interview state including questions, answers, and feedback

**TypeScript Interface:**

```typescript
interface InterviewSession {
  id: string;
  user_id: string | null;
  role: string;
  industry: string;
  created_at: Date;
  completed_at: Date | null;
  status: "in_progress" | "completed";
  questions: InterviewQuestion[];
  answers: InterviewAnswer[];
  overall_score: number | null; // 0-10
}

interface InterviewQuestion {
  id: number;
  question: string;
  category: "behavioral" | "technical" | "situational";
}

interface InterviewAnswer {
  question_id: number;
  answer: string;
  feedback: AnswerFeedback;
  score: number;
}
```

**Relationships:**
- Many InterviewSession → One User

## ResumeAnalysis

**Purpose:** Stores Resume Optimizer analysis results for caching and history

**TypeScript Interface:**

```typescript
interface ResumeAnalysis {
  id: string;
  resume_id: string;
  job_description: string | null;
  analyzed_at: Date;
  overall_score: number; // 0-100
  ats_score: number; // 0-100
  suggestions: ResumeSuggestion[];
}

interface ResumeSuggestion {
  category: "ATS Keywords" | "Action Verbs" | "Quantification" | "Formatting" | "Clarity" | "Impact";
  priority: "high" | "medium" | "low";
  issue: string;
  recommendation: string;
  example: {
    before: string;
    after: string;
  };
}
```

**Relationships:**
- Many ResumeAnalysis → One ResumeMetadata

---
