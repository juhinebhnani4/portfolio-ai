# Portfolio AI UI/UX Specification

## Introduction

This document defines the user experience goals, information architecture, user flows, and visual design specifications for **Portfolio AI**'s user interface. It serves as the foundation for visual design and frontend development, ensuring a cohesive and user-centered experience.

### Overall UX Goals & Principles

#### Target User Personas

**Primary User: The Job Seeker**
- Professionals seeking to create a polished online portfolio quickly
- Has a resume but lacks web development skills or design expertise
- Values speed, ease-of-use, and professional results
- Age range: 22-45, diverse technical backgrounds

**Secondary User: Career Transitioner**
- Mid-career professionals pivoting to new fields
- Needs to reframe experience in portfolio format
- May have multiple resumes for different career paths
- Values flexibility and customization options

**Tertiary User: Students & Recent Graduates**
- Students building their first professional portfolio
- Limited work experience, emphasis on projects and coursework
- Needs guidance on how to present academic achievements professionally
- Values educational content and examples

**Quaternary User: Freelancers & Creatives**
- Independent professionals showcasing diverse project work
- Needs visually compelling portfolio with strong project highlights
- Values customization and creative control over design
- May need multiple portfolio versions for different client types

**Quinary User: Executives & Senior Professionals**
- C-suite and senior leadership building executive presence
- Needs sophisticated, polished presentation emphasizing leadership and impact
- Values professional credibility and discretion
- Less focused on technical details, more on strategic achievements

#### Usability Goals

1. **Ease of learning**: New users can upload a resume and generate a portfolio within 5 minutes
2. **Efficiency of use**: Portfolio generation completes in under 10 seconds (aligned with Story 1.4)
3. **Error prevention**: Clear file format validation and helpful error messages for upload failures
4. **Immediate gratification**: Real-time live preview updates as AI generates portfolio content
5. **Trust & transparency**: Clear indication of AI processing status with explicit "Your data is not stored" messaging
6. **AI accuracy**: Prominent disclaimer that AI may hallucinate or misinterpret resume data, with easy correction tools

#### Design Principles

1. **Clarity over cleverness** - Simple, obvious interactions trump fancy animations
2. **Progressive disclosure** - Show resume upload first, reveal customization options after generation
3. **AI transparency** - Users should always know when AI is working and what it's doing
4. **Speed as a feature** - Eliminate unnecessary steps; optimize for the "happy path"
5. **Professional by default** - Generated portfolios use modern minimalist aesthetic without manual tweaking
6. **Complete creative control** - Users can completely rewrite any AI-generated content, not just minor edits

#### Change Log

| Date | Version | Description | Author |
|------|---------|-------------|--------|
| 2025-10-26 | 1.0 | Initial specification creation | Sally (UX Expert) |

## Information Architecture (IA)

### Site Map / Screen Inventory

```mermaid
graph TD
    A[Landing Page] --> B[Sign Up / Login]
    B --> C[Dashboard - My Portfolios]
    C --> D[Upload Resume]
    D --> E[Processing/Generation]
    E --> F[Portfolio Preview]
    F --> G[Customization Editor]
    G --> H[Export Options]
    F --> I[Start Over]
    I --> D
    H --> J[Download HTML/PDF]
    H --> K[Deploy to Hosting]
    H --> L[Get Shareable Link]
    C --> M[View Saved Portfolio]
    M --> F
    A --> N[How It Works]
    A --> O[Examples Gallery]
    A --> P[About/FAQ]
    K --> Q[Netlify/Vercel/GitHub Pages]
```

### Navigation Structure

**Primary Navigation:**
- Top bar with Portfolio AI logo/brand on left
- "Dashboard", "Examples", "How It Works" links (when logged in)
- User account menu with "My Portfolios", "Settings", "Logout" (when logged in)
- "Login" / "Sign Up" buttons (when logged out)
- "Create New Portfolio" prominent CTA button (when logged in)

**Secondary Navigation:**
- In-editor navigation for customization sections (About, Projects, Skills, Experience, Contact)
- Tab-based section switcher with visual indicators for completion status
- Always visible "Preview" toggle to switch between edit and preview modes
- Flexible navigation: users can jump between any workflow step

**Breadcrumb Strategy:**
- Visual progress indicator showing: Upload → Generate → Customize → Export
- **Clickable breadcrumbs** allowing users to jump back to any previous step
- Current step highlighted with checkmarks for completed steps
- Auto-save ensures no data loss when navigating between steps

## User Flows

### Flow 1: Primary Portfolio Generation Flow

**User Goal:** Upload a resume and generate a complete portfolio website

**Entry Points:** Dashboard "Create New Portfolio" button or Landing page "Get Started"

**Success Criteria:** User receives a generated portfolio preview with all sections populated

**Flow Diagram:**

```mermaid
graph TD
    A[Dashboard] --> B{User clicks 'Create New Portfolio'}
    B --> C[Upload Screen]
    C --> D{User selects/drags file}
    D --> E{File validation}
    E -->|Invalid format| F[Error: Supported formats PDF, DOCX, TXT, JSON]
    E -->|Too large >10MB| G[Error: File size limit 10MB]
    F --> C
    G --> C
    E -->|Valid| H[File uploaded successfully]
    H --> I[Show processing screen with real-time progress]
    I --> J[Claude AI generates portfolio - streaming updates]
    J --> K{Generation successful?}
    K -->|Yes| L[Show complete portfolio preview with live content]
    K -->|No - complete failure| M[Error: Generation failed - auto-retry]
    M --> N{Retry successful?}
    N -->|Yes| L
    N -->|No after 3 attempts| O[Manual retry button + support contact]
    L --> P[Auto-save portfolio to user account]
    P --> Q{User reviews content}
    Q --> R[Proceed to Customization or Export]
```

**Edge Cases & Error Handling:**
- **File too large (>10MB)**: Show error with file size limit and suggestion to compress or convert to different format
- **Unsupported file format**: Clear error listing supported formats (PDF, DOCX, TXT, JSON/LinkedIn export)
- **Corrupted/unreadable file**: Error suggesting re-export from source application with troubleshooting tips
- **API timeout (>30s)**: Auto-retry up to 3 times with exponential backoff, then show manual retry
- **Empty resume (no parseable content)**: Error explaining no content detected, offer format tips
- **Rate limit hit**: Friendly message with wait time estimate and option to upgrade
- **Network interruption during upload**: Auto-retry with progress preservation
- **Partial content generation (some sections missing)**: Treat as complete failure, retry entire generation
- **AI hallucination detection**: Show disclaimer on preview screen with "Review carefully - AI may misinterpret data"

**Notes:**
- Real-time streaming updates during 10-second generation to maintain engagement
- Auto-save immediately after successful generation
- Explicit "AI may hallucinate data" warning on first preview

---

### Flow 2: Portfolio Customization Flow

**User Goal:** Edit and refine AI-generated portfolio content with complete creative control

**Entry Points:** "Edit" button from portfolio preview or dashboard

**Success Criteria:** User makes desired changes with real-time preview and auto-save

**Flow Diagram:**

```mermaid
graph TD
    A[Portfolio Preview] --> B{User clicks 'Edit'}
    B --> C[Customization Editor loads]
    C --> D[Show all sections: About, Projects, Skills, Experience, Contact]
    D --> E{User selects section}
    E --> F[Section editor opens with rich text editing]
    F --> G{User makes changes}
    G --> H[Auto-save triggered after 2 seconds of inactivity]
    H --> I[Live preview updates in real-time]
    I --> J{Continue editing?}
    J -->|Yes| E
    J -->|No| K[User clicks 'Done' or 'Export']
    K --> L[Return to preview or proceed to export]
    E --> M{User clicks 'Reset to AI version'}
    M --> N[Confirmation dialog]
    N -->|Confirm| O[Restore original AI-generated content]
    O --> F
    N -->|Cancel| F
```

**Edge Cases & Error Handling:**
- **Auto-save fails**: Show persistent "Save failed - retrying" notification, queue changes locally
- **Offline editing**: Queue changes locally, sync when connection restored
- **Empty required fields**: Validation warning with visual indicators, prevent export until filled
- **Invalid contact info format**: Inline real-time validation for email, phone, URLs with helpful error messages
- **Too much content (text overflow)**: Character limit indicators with warnings before limit reached
- **Image uploads fail**: Clear error with retry, format/size requirements (max 2MB per image)
- **Version history limit**: Store last 20 versions with timestamps, allow undo/redo
- **Concurrent editing (future multi-device)**: Last write wins with conflict notification

**Notes:**
- Complete rewrite capability - users can delete and rewrite all content
- Undo/redo with version history (last 20 changes)
- "Reset to AI-generated version" option for each section
- Auto-save every 2 seconds after user stops typing

---

### Flow 3: Portfolio Export/Download/Deploy Flow

**User Goal:** Download portfolio or deploy to live hosting with shareable link

**Entry Points:** "Export" button from preview or editor

**Success Criteria:** User receives portfolio as single HTML file, PDF, deployed site URL, or shareable preview link

**Flow Diagram:**

```mermaid
graph TD
    A[Portfolio Preview] --> B{User clicks 'Export'}
    B --> C[Export options modal]
    C --> D{User selects option}
    D --> E[Download as HTML - Single File]
    D --> F[Download as PDF]
    D --> G[Deploy to Hosting]
    D --> H[Get Shareable Preview Link]
    E --> I[Generate self-contained HTML with inline CSS/JS]
    I --> J[Download single .html file]
    F --> K[Generate PDF with proper pagination]
    K --> L[Download .pdf file]
    G --> M{User selects hosting provider}
    M --> N[Netlify]
    M --> O[Vercel]
    M --> P[GitHub Pages]
    N --> Q[Deploy via API]
    O --> Q
    P --> Q
    Q --> R{Deploy successful?}
    R -->|Yes| S[Show live URL + QR code]
    R -->|No| T[Error with rollback + retry option]
    H --> U[Generate temporary shareable link - 30 day expiry]
    U --> V[Show link + QR code + copy button]
```

**Edge Cases & Error Handling:**
- **Download blocked by browser**: Instructions to allow downloads with browser-specific guidance
- **File generation fails**: Auto-retry once, then manual retry with error details
- **Deployment fails**: Clear error messages, automatic rollback, suggest manual HTML download alternative
- **Hosting authentication required**: OAuth flow for Netlify/Vercel, GitHub token for Pages
- **No storage space quota (deploy)**: Show upgrade options or suggest compression
- **Shareable link expired**: Notification with option to regenerate new link
- **PDF generation timeout**: Progress indicator, fallback to HTML download with instructions

**Notes:**
- MVP includes both HTML (single file) and PDF export
- Hosting deployment to Netlify, Vercel, and GitHub Pages is **must-have**
- Shareable preview links expire after 30 days, can be regenerated
- Single self-contained HTML file with inline CSS and minimal JavaScript

## Wireframes & Mockups

**Primary Design Files:** Figma (recommended for web-based collaboration)

**Figma File Reference:** _[To be created and linked]_

### Key Screen Layouts

#### Screen 1: Landing Page

**Purpose:** Convert visitors into users by clearly explaining the value proposition and showing examples

**Key Elements:**
- Hero section with clear headline: "Transform Your Resume into a Professional Portfolio in Minutes"
- Subheading emphasizing AI-powered, no coding required, modern minimalist design
- Prominent "Get Started Free" CTA button
- Visual showcase of 3-4 example portfolios (carousel or grid)
- "How It Works" section with 3-step process: Upload → AI Generates → Customize & Deploy
- Examples Gallery section with filtering by industry/role
- Footer with FAQ, About, Privacy Policy, Terms of Service

**Interaction Notes:**
- Scroll-triggered animations for "How It Works" steps
- Example portfolio cards show hover preview with "Use This Template" button
- Sticky CTA button in nav bar after scroll
- Mobile-responsive with hamburger menu

**Design File Reference:** _Figma frame: Landing-Page-v1_

---

#### Screen 2: Onboarding Tutorial (First-Time Users)

**Purpose:** Guide new users through the portfolio creation process with interactive walkthrough

**Key Elements:**
- **Step 1:** Welcome modal overlay
  - "Welcome to Portfolio AI!" headline
  - Brief value proposition (1 sentence)
  - "Take a quick tour" or "Skip tutorial" options
- **Step 2:** Spotlight on Template Gallery
  - Dimmed background with spotlight on template gallery
  - Tooltip: "Choose a template that matches your style"
  - Progress indicator: 1 of 5
- **Step 3:** Spotlight on Upload Area
  - Tooltip: "Upload your resume in PDF, DOCX, TXT, or JSON format"
  - Progress indicator: 2 of 5
- **Step 4:** Preview of AI Generation Screen
  - Animated preview showing AI working
  - Tooltip: "Our AI analyzes your resume and creates professional content"
  - Progress indicator: 3 of 5
- **Step 5:** Preview of Editor
  - Tooltip: "Customize everything - you have complete creative control"
  - Progress indicator: 4 of 5
- **Step 6:** Preview of Export Options
  - Tooltip: "Download or deploy to live hosting when ready"
  - "Get Started" CTA button
  - Progress indicator: 5 of 5

**Interaction Notes:**
- Tutorial uses spotlight overlay (dimmed background with highlighted element)
- "Next", "Back", "Skip Tutorial" buttons on each step
- Tutorial can be restarted from user settings
- Auto-dismiss after completion, show "Tutorial completed" badge
- Mobile version shows simplified 3-step tutorial

**Design File Reference:** _Figma frame: Onboarding-Tutorial_

---

#### Screen 3: Template Gallery

**Purpose:** Allow users to preview and select visual template styles before uploading resume

**Key Elements:**
- Modal or full-page template browser
- Grid layout showing template previews (3 columns desktop, 1 column mobile)
- Template categories/filters:
  - **By Industry:** Tech, Creative, Business, Academic, Executive
  - **By Style:** Minimalist, Modern, Bold, Classic, Elegant
  - **By Color:** Monochrome, Colorful, Dark Mode, Light Mode
- Each template card shows:
  - Full preview thumbnail
  - Template name (e.g., "Modern Tech", "Elegant Executive")
  - Style tags
  - "Preview" button (opens full-screen preview)
  - "Select Template" button
- Selected template highlighted with checkmark
- "Continue with [Template Name]" sticky bottom button

**Interaction Notes:**
- Hover on template card shows enlarged preview
- Click "Preview" opens full-screen scrollable preview with sample content
- Filter selections update grid in real-time
- Selected template persists throughout session
- Can change template later from customization editor
- Search bar for template names/tags

**Design File Reference:** _Figma frame: Template-Gallery_

---

#### Screen 4: Dashboard (My Portfolios)

**Purpose:** Central hub for managing all user portfolios

**Key Elements:**
- Header with "Welcome back, [Name]" greeting
- Large "+ Create New Portfolio" card (prominent placement)
  - Shows "Choose Template" as first step
- Grid of existing portfolio cards showing:
  - Portfolio preview thumbnail
  - Title (editable inline)
  - Template name badge
  - Last edited timestamp
  - Quick actions: Edit, Preview, Export, Duplicate, Delete
  - Status badge: "Draft" or "Published"
- Filter/sort options: Recent, A-Z, by template, by creation date
- Empty state for new users: "Create your first portfolio!" with onboarding CTA
- Settings icon (top-right) for account preferences

**Interaction Notes:**
- Hover on portfolio card shows quick preview lightbox
- Delete action requires confirmation modal
- Duplicate creates copy with "-Copy" suffix
- Card click opens portfolio preview
- Inline title editing with Enter to save
- Tutorial restart option in settings

**Design File Reference:** _Figma frame: Dashboard_

---

#### Screen 5: Upload Resume Screen

**Purpose:** Accept resume file upload with template selection and clear validation feedback

**Key Elements:**
- Selected template preview card (top-right corner) with "Change Template" link
- Large drag-and-drop zone with file icon
- "Drag file here or click to browse" instruction
- Supported formats clearly listed: PDF, DOCX, TXT, JSON (LinkedIn export)
- File size limit indicator: "Max 10MB"
- Alternative input: "Import from LinkedIn" button (future feature)
- Privacy reassurance badge: "🔒 Your data is not stored permanently"
- Progress bar during file upload
- File preview after successful upload:
  - File name and size
  - Format icon
  - "Remove/Replace File" option
  - "Continue with [Template Name]" button

**Interaction Notes:**
- Drag-over state with animated border highlight
- Real-time file validation with specific error messages
- Template preview shows how the selected style will look
- "Change Template" reopens template gallery modal
- Animated transition to processing screen

**Design File Reference:** _Figma frame: Upload-Screen_

---

#### Screen 6: Processing/Generation Screen

**Purpose:** Maintain user engagement during AI generation with transparent progress updates

**Key Elements:**
- Selected template preview (small, top-right) showing style
- Animated AI brain or robot icon (center)
- Progress bar with percentage (0-100%)
- Real-time status messages streaming:
  - "Parsing resume content..."
  - "Analyzing work experience..."
  - "Generating project descriptions..."
  - "Creating professional bio..."
  - "Applying [Template Name] styling..."
  - "Finalizing portfolio..."
- Time estimate: "Almost done! ~8 seconds remaining"
- "⚠️ AI may hallucinate data - please review carefully" disclaimer with info tooltip
- Background pattern matching template style
- Fun facts or tips rotating every 3 seconds: "Tip: You can edit everything later!"

**Interaction Notes:**
- Streaming text updates every 1-2 seconds
- Progress bar animates smoothly (not jumpy)
- No "Cancel" button (committed to generation)
- Auto-transition to preview when complete
- Confetti or success animation on completion
- Template preview subtly animates (pulse effect)

**Design File Reference:** _Figma frame: Processing-Screen_

---

#### Screen 7: Portfolio Preview Screen

**Purpose:** Show generated portfolio with clear next action options

**Key Elements:**
- Full-screen portfolio preview in iframe/preview container
- Top action bar (sticky) with:
  - Template name badge with "Change Template" option
  - "Edit Portfolio" button (primary)
  - "Export" button (secondary)
  - "Start Over" button (tertiary/text link)
  - Auto-save indicator: "✓ All changes saved"
- Zoom controls for preview: 50%, 75%, 100%, 125%, Fit
- Device preview toggle: Desktop / Tablet / Mobile views
- Warning banner (dismissible): "⚠️ Review carefully - AI may have misinterpreted your resume"
- Scroll through all portfolio sections with section jump navigation
- Floating feedback button: "Something wrong? Give feedback"

**Interaction Notes:**
- Preview is fully interactive (clickable links, scrollable sections)
- Device preview changes viewport width with smooth transition
- "Edit" opens customization editor in split view
- "Change Template" shows template picker, re-applies styling
- Action bar shadows on scroll for depth
- Section jump nav shows active section on scroll

**Design File Reference:** _Figma frame: Preview-Screen_

---

#### Screen 8: Customization Editor

**Purpose:** Allow complete content editing with real-time preview and markdown support

**Key Elements:**
- Split-screen layout:
  - **Left Panel:** Editable content sections (60% width)
  - **Right Panel:** Live preview (40% width)
- Top toolbar:
  - Template selector dropdown
  - Undo/Redo buttons (with keyboard shortcuts shown)
  - "Rich Text" / "Markdown" toggle
  - "Preview Full Screen" button
  - "Export" button
  - Auto-save indicator
- Left panel section tabs/accordion:
  - **About** (single section)
  - **Projects** (repeatable items with +/- buttons)
  - **Skills** (categorized lists)
  - **Experience** (repeatable items with +/- buttons)
  - **Contact** (form fields with validation)
- Per-section controls:
  - Rich text editor toolbar (or Markdown syntax help)
  - Character count indicators
  - "Reset to AI version" button
  - Validation warnings inline
- Expandable/collapsible sections for focus
- Version history sidebar (slide-in): Last 20 versions with timestamps

**Interaction Notes:**
- Real-time preview updates as user types (debounced 500ms)
- Markdown mode shows syntax highlighting and live preview
- Rich text mode has formatting toolbar (Bold, Italic, Lists, Links, Headings)
- Collapse/expand sections with smooth animation
- Add/remove project and experience items with smooth transitions
- Validation warnings appear inline with red border + message
- Template change applies instantly to preview
- Mobile view: Stacked editor and preview with toggle tabs
- Drag-and-drop to reorder projects/experience items
- Keyboard shortcuts overlay (Ctrl+/ or Cmd+/)

**Design File Reference:** _Figma frame: Customization-Editor_

---

#### Screen 9: Export Options Modal

**Purpose:** Present all export/deploy options clearly with success states

**Key Elements:**
- Modal overlay (centered, 800px width)
- Header: "Export Your Portfolio"
- 4 option cards in 2x2 grid:
  1. **📄 Download HTML**
     - "Single file, ready to upload anywhere"
     - File size estimate: ~50KB
     - "Download .html" button
  2. **📑 Download PDF**
     - "Printable version for offline use"
     - Page count estimate
     - "Download .pdf" button
  3. **🚀 Deploy to Hosting**
     - "Live website with custom URL"
     - Provider logos: Netlify, Vercel, GitHub Pages
     - "Choose Provider" button
  4. **🔗 Get Shareable Link**
     - "Preview link for feedback (30-day expiry)"
     - "Generate Link" button
- Progress indicators during generation/deployment
- Success state shows:
  - Checkmark icon
  - Download link or live URL
  - QR code for mobile access
  - "Copy Link" button with tooltip
  - Social share buttons (LinkedIn, Twitter)

**Interaction Notes:**
- Card hover effect with subtle lift
- Download triggers immediately on button click
- Deploy option opens provider selection sub-modal with OAuth flow
- Copy link button shows "Copied!" tooltip confirmation
- QR code can be downloaded as image
- Success state allows going back to choose another export option
- Close modal returns to preview screen

**Design File Reference:** _Figma frame: Export-Modal_

---

#### Screen 10: Template Change Confirmation

**Purpose:** Warn users about content reformatting when changing templates

**Key Elements:**
- Modal overlay (confirmation dialog)
- Warning icon
- Headline: "Change Template?"
- Message: "Switching to [New Template Name] will reformat your content. All your text and data will be preserved, but styling and layout will change."
- Preview comparison:
  - Left: Current template preview (small)
  - Right: New template preview (small)
- Checkbox: "Remember my choice and don't ask again"
- Action buttons:
  - "Cancel" (secondary)
  - "Change Template" (primary)

**Interaction Notes:**
- Shows side-by-side comparison of current vs. new template
- Clicking outside modal or "Cancel" dismisses without changes
- "Change Template" applies new template immediately with transition animation
- "Remember choice" skips this confirmation in future template changes

**Design File Reference:** _Figma frame: Template-Change-Confirmation_

## Component Library / Design System

**Design System Approach:**

Custom lightweight design system optimized for Portfolio AI with a **modern minimalist aesthetic**. We'll use **Shadcn/ui** or **Tailwind CSS** as the foundation, customized for specific needs.

**Philosophy:**
- Accessibility-first (WCAG 2.1 AA minimum)
- Consistent visual language
- Reusable across all screens
- Performance-optimized (minimal bundle size)

### Core Components

#### 1. Button Component

**Purpose:** Primary interactive element for all CTAs and actions

**Variants:** Primary (filled), Secondary (outlined), Tertiary (text-only), Danger (destructive), Icon-only

**States:** Default, Hover, Active, Disabled, Loading

**Usage Guidelines:**
- Primary for main actions (Create Portfolio, Export)
- Secondary for alternatives (Cancel, Back)
- Always include loading state for async actions

---

#### 2. Input Field Component

**Purpose:** Text input for forms and inline editing

**Variants:** Text input, Text area, File upload, Search input

**States:** Empty, Filled, Focus, Error, Disabled, Valid

**Usage Guidelines:**
- Always include accessible labels
- Real-time validation for contact info
- Character count for limited fields

---

#### 3. Card Component

**Purpose:** Container for portfolio items, templates, dashboard cards

**Variants:** Portfolio card, Template card, Feature card, Export option card

**States:** Default, Hover (subtle lift), Selected, Loading skeleton

**Usage Guidelines:**
- Subtle shadows only (modern minimalist)
- Hover states should feel responsive

---

#### 4. Modal/Dialog Component

**Purpose:** Overlays for confirmations, export options, onboarding

**Variants:** Full modal, Confirmation dialog, Side panel

**States:** Opening, Open, Closing

**Usage Guidelines:**
- Close button always visible
- Backdrop click closes (unless critical)
- Escape key support
- Focus trap for accessibility
- Smooth 300ms animations

---

#### 5. Progress Bar Component

**Purpose:** Show upload, generation, export progress

**Variants:** Determinate (with %), Indeterminate (pulse), Step progress

**States:** In progress, Complete, Error

**Usage Guidelines:**
- Determinate for measurable progress
- Always include text status
- Smooth animation (no jumps)

---

#### 6. Tooltip Component

**Purpose:** Contextual help and information

**Variants:** Info tooltip, Inline tooltip, Tour tooltip (onboarding)

**States:** Hidden, Visible

**Usage Guidelines:**
- 500ms hover delay
- Position intelligently
- 1-2 sentences max
- Keyboard accessible

---

#### 7. Navigation Tabs Component

**Purpose:** Section switcher in editor and settings

**Variants:** Horizontal tabs, Vertical tabs, Pills

**States:** Active, Inactive, Disabled, Hover

**Usage Guidelines:**
- Clear active state distinction
- Smooth indicator transition
- Keyboard arrow navigation

---

#### 8. Rich Text Editor Component

**Purpose:** Content editing in customization editor

**Variants:** Full editor (toolbar), Inline editor, Markdown editor

**States:** Edit mode, Preview mode, Focused, Disabled

**Usage Guidelines:**
- Sticky or contextual toolbar
- Keyboard shortcuts (Ctrl+B, etc.)
- Real-time character count
- Markdown preview side-by-side

---

#### 9. Badge/Tag Component

**Purpose:** Status indicators, categories, labels

**Variants:** Status badge (Draft/Published), Category tag, Count badge

**States:** Default, Interactive (clickable)

**Usage Guidelines:**
- Minimal color use (modern minimalist)
- Consistent sizing
- Not color-only (accessibility)

---

#### 10. Toast Notification Component

**Purpose:** Temporary feedback messages

**Variants:** Success (green), Error (red), Warning (yellow), Info (blue)

**States:** Entering, Visible, Exiting

**Usage Guidelines:**
- Auto-dismiss after 4s (except errors)
- Stack vertically
- Announced to screen readers

## Branding & Style Guide

**Brand Guidelines:** Portfolio AI follows a **modern minimalist** aesthetic emphasizing clarity, professionalism, and trust.

### Visual Identity

**Brand Personality:**
- Professional yet approachable
- Intelligent but not intimidating
- Modern and clean
- Trustworthy and transparent
- Empowering (helping users succeed)

**Design Language:**
- Generous white space
- Subtle shadows and depth
- Clean typography hierarchy
- Purposeful color use (not decorative)
- Focus on content over ornamentation

### Color Palette

| Color Type | Hex Code | RGB | Usage |
|------------|----------|-----|-------|
| **Primary** | `#2563EB` | rgb(37, 99, 235) | Primary buttons, links, active states, brand accents |
| **Primary Dark** | `#1E40AF` | rgb(30, 64, 175) | Primary button hover, emphasis |
| **Primary Light** | `#DBEAFE` | rgb(219, 234, 254) | Primary backgrounds, subtle highlights |
| **Secondary** | `#64748B` | rgb(100, 116, 139) | Secondary buttons, less important UI elements |
| **Accent** | `#8B5CF6` | rgb(139, 92, 246) | AI/generation features, special callouts |
| **Success** | `#10B981` | rgb(16, 185, 129) | Success messages, confirmations, completed states |
| **Warning** | `#F59E0B` | rgb(245, 158, 11) | Warnings, important notices, AI hallucination alerts |
| **Error** | `#EF4444` | rgb(239, 68, 68) | Errors, destructive actions, validation failures |
| **Neutral 900** | `#0F172A` | rgb(15, 23, 42) | Primary text, headings |
| **Neutral 600** | `#475569` | rgb(71, 85, 105) | Secondary text, descriptions |
| **Neutral 400** | `#94A3B8` | rgb(148, 163, 184) | Placeholder text, disabled states |
| **Neutral 200** | `#E2E8F0` | rgb(226, 232, 240) | Borders, dividers |
| **Neutral 100** | `#F1F5F9` | rgb(241, 245, 249) | Background (subtle), card backgrounds |
| **Neutral 50** | `#F8FAFC` | rgb(248, 250, 252) | Page background |
| **White** | `#FFFFFF` | rgb(255, 255, 255) | Card backgrounds, modals, contrast |

**Color Usage Notes:**
- Use Primary for main actions and brand identity
- Accent (purple) specifically for AI-related features to create visual association
- Maintain 4.5:1 contrast ratio minimum for text (WCAG AA)
- Neutral palette provides hierarchy without distraction
- Limit color use - rely on typography and spacing for hierarchy

### Typography

#### Font Families

- **Primary (UI):** Inter (Google Fonts) - Clean, highly legible sans-serif for interface
- **Secondary (Headings):** Plus Jakarta Sans (Google Fonts) - Modern, friendly for headings and emphasis
- **Monospace (Code):** JetBrains Mono (Google Fonts) - For markdown mode and technical content

**Font Loading Strategy:**
- Use `font-display: swap` for performance
- Subset fonts to Latin characters only
- Include weights: 400 (regular), 500 (medium), 600 (semibold), 700 (bold)

#### Type Scale

| Element | Font Family | Size | Weight | Line Height | Letter Spacing | Usage |
|---------|-------------|------|--------|-------------|----------------|-------|
| **H1** | Plus Jakarta Sans | 48px (3rem) | 700 | 1.2 | -0.02em | Landing page hero |
| **H2** | Plus Jakarta Sans | 36px (2.25rem) | 700 | 1.3 | -0.01em | Section headings |
| **H3** | Plus Jakarta Sans | 24px (1.5rem) | 600 | 1.4 | -0.01em | Subsection headings |
| **H4** | Plus Jakarta Sans | 20px (1.25rem) | 600 | 1.4 | 0 | Card titles |
| **Body Large** | Inter | 18px (1.125rem) | 400 | 1.6 | 0 | Emphasis text, intro paragraphs |
| **Body** | Inter | 16px (1rem) | 400 | 1.6 | 0 | Main content, descriptions |
| **Body Small** | Inter | 14px (0.875rem) | 400 | 1.5 | 0 | Captions, metadata, helper text |
| **Button** | Inter | 16px (1rem) | 500 | 1.2 | 0.01em | Button labels |
| **Label** | Inter | 14px (0.875rem) | 500 | 1.4 | 0.01em | Form labels, nav items |
| **Caption** | Inter | 12px (0.75rem) | 400 | 1.4 | 0.02em | Timestamps, counts, tiny text |
| **Code** | JetBrains Mono | 14px (0.875rem) | 400 | 1.6 | 0 | Markdown, technical content |

**Typography Guidelines:**
- Use rem units for accessibility (respects user font size preferences)
- Maintain clear hierarchy through size, weight, and color
- Line height provides breathing room (1.5-1.6 for body text)
- Tight letter spacing on large headings (-0.02em to -0.01em)
- Slightly increased letter spacing on small text for legibility

### Iconography

**Icon Library:** [Lucide Icons](https://lucide.dev/) or [Heroicons](https://heroicons.com/)

**Reasoning:** Both are modern, minimal, consistent with design aesthetic, open-source, and React-friendly.

**Icon Usage Guidelines:**
- **Size:** 16px, 20px, 24px (consistent with 4px grid)
- **Stroke Width:** 2px (medium weight for clarity)
- **Color:** Inherit from parent text color or use neutral/primary colors
- **Spacing:** Minimum 8px padding around interactive icons
- **Accessibility:** Always include `aria-label` for icon-only buttons
- **Animation:** Subtle rotation/scale on interactive icons (e.g., loading spinners)

**Key Icons Used:**
- Upload: `upload-cloud` or `file-plus`
- AI Generation: `sparkles` or `cpu`
- Edit: `pencil` or `edit-3`
- Export: `download` or `share-2`
- Success: `check-circle`
- Error: `x-circle` or `alert-circle`
- Warning: `alert-triangle`
- Info: `info`
- Close: `x`
- Settings: `settings`
- User: `user-circle`

### Spacing & Layout

**Grid System:** 12-column responsive grid

**Breakpoints:**
- Mobile: 0-640px
- Tablet: 641-1024px
- Desktop: 1025-1440px
- Wide: 1441px+

**Spacing Scale (based on 4px base unit):**

| Token | Value | Usage |
|-------|-------|-------|
| `space-1` | 4px | Tiny gaps, icon spacing |
| `space-2` | 8px | Small gaps between related elements |
| `space-3` | 12px | Default spacing within components |
| `space-4` | 16px | Standard spacing between elements |
| `space-6` | 24px | Medium section spacing |
| `space-8` | 32px | Large section spacing |
| `space-12` | 48px | Extra large section spacing |
| `space-16` | 64px | Page section dividers |
| `space-24` | 96px | Hero sections, major divisions |

**Layout Guidelines:**
- Use consistent spacing scale (4px increments)
- Maximum content width: 1280px (centered on wide screens)
- Generous padding on mobile (16px minimum)
- Card padding: 24px (desktop), 16px (mobile)
- Button padding: 12px 24px (medium), 8px 16px (small)

**Border Radius:**
- Small (inputs, badges): 6px
- Medium (buttons, cards): 8px
- Large (modals, images): 12px
- Full (pills, avatars): 9999px

**Shadows (subtle, modern minimalist):**
- Small: `0 1px 2px rgba(0, 0, 0, 0.05)`
- Medium: `0 4px 6px rgba(0, 0, 0, 0.07)`
- Large: `0 10px 15px rgba(0, 0, 0, 0.1)`
- XL (modals): `0 20px 25px rgba(0, 0, 0, 0.15)`

## Accessibility Requirements

**Compliance Target:**

**Standard:** WCAG 2.1 Level AA (minimum)

**Goal:** Achieve AAA where possible without compromising UX

### Key Requirements

#### Visual

- **Color contrast ratios:**
  - Normal text (16px+): 4.5:1 minimum
  - Large text (24px+): 3:1 minimum
  - Interactive elements: 3:1 minimum
  - Aim for 7:1 (AAA) for body text where possible

- **Focus indicators:**
  - Visible focus ring on all interactive elements
  - 2px solid outline with 2px offset
  - Use primary color (#2563EB) for focus states
  - Never remove focus styles (`:focus-visible` for keyboard-only)

- **Text sizing:**
  - Minimum 14px for body text (16px preferred)
  - Support browser zoom up to 200%
  - Use rem units to respect user preferences
  - No text in images (use proper HTML text)

#### Interaction

- **Keyboard navigation:**
  - All functionality accessible via keyboard
  - Logical tab order following visual flow
  - Skip links for main content
  - Keyboard shortcuts documented (Ctrl+/ for shortcut overlay)
  - Modal focus traps (tab cycles within modal)
  - Arrow key navigation for tabs and lists

- **Screen reader support:**
  - Semantic HTML (headings, landmarks, lists)
  - ARIA labels for icon-only buttons
  - ARIA live regions for dynamic content (toasts, progress updates)
  - Alt text for all images (decorative images: `alt=""`)
  - Form labels properly associated with inputs
  - Error messages announced to screen readers

- **Touch targets:**
  - Minimum 44x44px for all interactive elements (WCAG AAA)
  - Adequate spacing between touch targets (8px minimum)
  - Larger targets on mobile (48x48px preferred)

#### Content

- **Alternative text:**
  - Descriptive alt text for meaningful images
  - Empty alt (`alt=""`) for decorative images
  - Icon buttons must have `aria-label`
  - SVG icons include `<title>` elements

- **Heading structure:**
  - Proper heading hierarchy (H1 → H2 → H3, no skipping)
  - One H1 per page
  - Headings describe content accurately
  - Use headings for structure, not just styling

- **Form labels:**
  - All form inputs have associated labels
  - Use `<label>` elements with `for` attribute
  - Placeholder text is NOT a replacement for labels
  - Error messages linked to inputs via `aria-describedby`
  - Required fields indicated with `aria-required` and visual indicator

### Testing Strategy

**Automated Testing:**
- Axe DevTools or WAVE browser extension
- Lighthouse accessibility audit (aim for 95+ score)
- ESLint plugin: eslint-plugin-jsx-a11y

**Manual Testing:**
- Keyboard-only navigation testing
- Screen reader testing (NVDA on Windows, VoiceOver on macOS/iOS)
- Color blindness simulation (Chrome DevTools)
- Zoom testing (200%, 400%)
- Mobile accessibility testing

**User Testing:**
- Include users with disabilities in testing
- Test with actual assistive technology users
- Document and fix issues promptly

## Responsiveness Strategy

### Breakpoints

| Breakpoint | Min Width | Max Width | Target Devices | Layout Changes |
|------------|-----------|-----------|----------------|----------------|
| **Mobile** | 0px | 640px | Phones | Single column, stacked layout, hamburger menu |
| **Tablet** | 641px | 1024px | Tablets, small laptops | 2-column grid, collapsible sidebar |
| **Desktop** | 1025px | 1440px | Laptops, desktops | 3-column grid, split-screen editor |
| **Wide** | 1441px+ | - | Large displays, 4K | Max-width container (1280px), extra whitespace |

### Adaptation Patterns

**Layout Changes:**
- **Mobile:** Single column, full-width cards, vertical stacking
- **Tablet:** 2-column grid for portfolios/templates, sidebar navigation
- **Desktop:** 3-column grid, split-screen editor (60/40), side-by-side comparisons
- **Wide:** Centered content with max-width, generous margins

**Navigation Changes:**
- **Mobile:** Hamburger menu, bottom navigation bar, full-screen modals
- **Tablet:** Collapsed sidebar with toggle, horizontal tabs
- **Desktop:** Full navigation in header, persistent sidebar
- **Wide:** Same as desktop (no additional changes)

**Content Priority:**
- **Mobile:** Critical actions first (Create Portfolio), hide secondary features in menu
- **Tablet:** Show more metadata on cards (last edited, template name)
- **Desktop:** Show all information, quick actions on hover
- **Wide:** Additional context (preview thumbnails larger)

**Interaction Changes:**
- **Mobile:** Touch-optimized (48px targets), swipe gestures, bottom sheets
- **Tablet:** Hybrid touch/cursor interactions
- **Desktop:** Hover states, tooltips, keyboard shortcuts
- **Wide:** Same as desktop

**Specific Component Adaptations:**
- **Editor:** Mobile = stacked (edit/preview toggle tabs), Desktop = split-screen
- **Template Gallery:** Mobile = 1 column, Tablet = 2 columns, Desktop/Wide = 3 columns
- **Dashboard:** Mobile = 1 column, Tablet = 2 columns, Desktop = 3 columns, Wide = 4 columns
- **Modals:** Mobile = full-screen, Tablet/Desktop = centered overlay

## Animation & Micro-interactions

### Motion Principles

1. **Purposeful, not decorative** - Every animation should enhance UX
2. **Fast and subtle** - Animations should feel instant (200-400ms max)
3. **Respectful** - Honor `prefers-reduced-motion` for accessibility
4. **Natural** - Use easing curves that mimic real-world physics
5. **Consistent** - Same animation patterns throughout the app

**Easing Functions:**
- **Ease-out:** Entering elements (quick start, slow end) - `cubic-bezier(0, 0, 0.2, 1)`
- **Ease-in:** Exiting elements (slow start, quick end) - `cubic-bezier(0.4, 0, 1, 1)`
- **Ease-in-out:** Moving elements (smooth both ends) - `cubic-bezier(0.4, 0, 0.2, 1)`

**Reduced Motion:**
```css
@media (prefers-reduced-motion: reduce) {
  * {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
  }
}
```

### Key Animations

- **Page transitions:** Fade in (300ms ease-out) - New pages fade in smoothly
- **Modal enter:** Fade + scale from 0.95 to 1 (300ms ease-out) - Modals appear to grow
- **Modal exit:** Fade + scale from 1 to 0.95 (200ms ease-in) - Modals shrink away
- **Toast notifications:** Slide in from top (300ms ease-out), fade out after delay
- **Button hover:** Scale 1.02 + shadow increase (150ms ease-out) - Subtle lift effect
- **Card hover:** Lift (translateY -2px) + shadow increase (200ms ease-out)
- **Loading spinner:** Continuous rotation (1s linear infinite) - AI generation, file upload
- **Progress bar:** Smooth width transition (500ms ease-out) - Avoid jumpy updates
- **Skeleton loading:** Shimmer effect (1.5s ease-in-out infinite) - Content placeholders
- **Success checkmark:** Scale + check path draw (400ms ease-out) - Completion feedback
- **Input focus:** Border color transition (150ms ease-out) - Smooth state change
- **Tab indicator:** Slide to active tab (250ms ease-out) - Underline or background
- **Accordion expand/collapse:** Height transition (300ms ease-in-out) - Smooth reveal
- **Confetti (generation complete):** Particle animation (2s ease-out) - Celebratory moment

**Animation Implementation:**
- Use CSS transitions for simple state changes
- Use CSS animations for continuous/complex motion
- Use Framer Motion or similar library for advanced animations
- Implement loading skeletons for async content
- Add micro-interactions on user actions (button clicks, toggles)

## Performance Considerations

### Performance Goals

- **Page Load:** First Contentful Paint < 1.5s, Time to Interactive < 3s
- **Interaction Response:** < 100ms for UI feedback, < 1s for network requests
- **Animation FPS:** Consistent 60 FPS (16.67ms per frame)
- **Bundle Size:** Initial JS < 200KB gzipped, CSS < 50KB gzipped

### Design Strategies

**Optimize Assets:**
- Use WebP/AVIF for images with PNG/JPG fallbacks
- Lazy load images below the fold
- SVG icons (smaller than image sprites)
- Optimize font loading (subset, `font-display: swap`)

**Code Splitting:**
- Route-based code splitting (load dashboard code only when needed)
- Lazy load heavy components (rich text editor, PDF generator)
- Defer non-critical JavaScript

**Rendering Performance:**
- Virtual scrolling for long lists (template gallery, dashboard)
- Debounce real-time preview updates (500ms)
- Use CSS transforms for animations (GPU-accelerated)
- Avoid layout thrashing (batch DOM reads/writes)

**Network Optimization:**
- Cache API responses (portfolios, templates)
- Optimistic UI updates (show changes immediately)
- Compression (gzip/brotli for all text assets)
- CDN for static assets

**Perceived Performance:**
- Skeleton loaders for async content
- Optimistic UI updates (save before server confirms)
- Progress indicators for long operations
- Instant feedback on interactions

## Next Steps

### Immediate Actions

1. **Create Figma Design Files**
   - Set up design file with components library
   - Create wireframes for all 10 key screens
   - Design high-fidelity mockups for critical paths
   - Export assets and specs for development

2. **Design System Implementation**
   - Set up Tailwind CSS or Shadcn/ui
   - Create custom theme with color palette and typography
   - Build component library in Storybook
   - Document component usage and variants

3. **Stakeholder Review**
   - Present wireframes and style guide to team
   - Gather feedback from potential users
   - Validate accessibility approach
   - Confirm technical feasibility with dev team

4. **Template Design**
   - Design 5-8 initial portfolio templates
   - Cover key industries: Tech, Creative, Business, Academic, Executive
   - Ensure templates are responsive and accessible
   - Create sample portfolios for gallery

5. **Prepare for Development Handoff**
   - Finalize Figma prototypes with interactions
   - Create design tokens (colors, spacing, typography)
   - Write component specifications
   - Set up design-dev collaboration workflow

### Design Handoff Checklist

- [ ] All user flows documented and validated
- [ ] Component inventory complete with variants and states
- [ ] Accessibility requirements defined and validated
- [ ] Responsive strategy clear with breakpoint specifications
- [ ] Brand guidelines incorporated (colors, typography, spacing)
- [ ] Performance goals established and communicated
- [ ] 5-8 portfolio templates designed
- [ ] Onboarding tutorial flow designed
- [ ] Template gallery UI finalized
- [ ] Figma files organized and shared with dev team
- [ ] Design tokens exported for development
- [ ] Component documentation in Storybook or similar

### Open Questions & Future Enhancements

**Open Questions:**
- Should we add dark mode support in MVP or post-launch?
- Do we need A/B testing infrastructure for template recommendations?
- Should onboarding tutorial be mandatory or skippable?
- How do we handle internationalization (i18n) in the future?

**Future Enhancements:**
- Custom domain support for deployed portfolios
- Team collaboration features (share drafts, get feedback)
- Portfolio analytics (views, clicks, engagement)
- AI-powered template recommendations based on resume content
- Custom CSS editor for advanced users
- Portfolio version history and rollback
- Integration with job boards (LinkedIn, Indeed)
- Portfolio themes marketplace (community templates)

---

## Document Summary

This UI/UX Specification defines the complete user experience for Portfolio AI, a modern application that transforms resumes into professional portfolio websites using Claude AI.

**Key Decisions Made:**
- **5 User Personas:** Job Seekers, Career Transitioners, Students, Freelancers, Executives
- **Modern Minimalist Aesthetic:** Clean, professional, accessible design
- **Full-Featured MVP (Option C):** Authentication, dashboard, templates, complete editing
- **Accessibility-First:** WCAG 2.1 AA compliance minimum
- **Real-Time Experience:** Live preview, auto-save, streaming AI generation
- **Complete Creative Control:** Users can fully rewrite AI-generated content
- **Multiple Export Options:** HTML, PDF, and deployment to Netlify/Vercel/GitHub Pages

**Next Step:** Proceed to detailed Figma design and front-end architecture specification.

---

**Document Version:** 1.0
**Last Updated:** 2025-10-26
**Created By:** Sally (UX Expert) 🎨

