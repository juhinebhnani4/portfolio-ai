# AI-Generated UI Prompts - Portfolio AI Platform

This document contains **production-ready prompts** for v0.dev, Lovable, or similar AI frontend tools to generate an award-winning, playful, futuristic UI for the Portfolio AI Platform.

---

## Tech Stack Context

- **Frontend**: Next.js 14.2+, TypeScript 5.3+, React 18.2+
- **Styling**: Tailwind CSS 3.4+
- **State**: React Context API + Zustand
- **Components**: shadcn/ui (Radix UI primitives)
- **Backend API**: FastAPI (Python) at `http://localhost:8000`

---

## 🎨 Design Vision

**Style**: Award-winning agency / Creative artistic showcase
**Vibe**: Fun, playful, cutting-edge, futuristic
**Audience**: All job seekers (career shifters)
**Key Features**:
- Jaw-dropping animations
- Playful micro-interactions
- Premium typography
- Gradient mesh backgrounds
- Glass-morphism effects
- 3D elements where appropriate
- Confetti and celebration moments
- Smooth scroll animations

---

# PROMPT 1: Landing Page Hero & Features

## Copy-Paste This Into v0.dev or Lovable:

```
Create a stunning, award-winning landing page for "Career AI Platform" - an AI-powered portfolio generator for job seekers.

TECH STACK:
- Next.js 14 with App Router
- TypeScript
- Tailwind CSS 3.4
- Framer Motion for animations
- React 18

DESIGN STYLE:
- Fun, playful, and futuristic
- Creative agency / artistic showcase vibe
- Award-winning level polish
- Gradient mesh backgrounds (NOT boring linear gradients)
- Glass-morphism cards
- Smooth animations throughout
- Mobile-first responsive

HIGH-LEVEL GOAL:
Create a landing page (app/page.tsx) that makes visitors say "WOW!" with animations, playful interactions, and cutting-edge design.

DETAILED INSTRUCTIONS:

1. HEADER/NAVIGATION (sticky, glass-morphism)
   - Logo text: "Career AI Platform" with gradient text effect (cyan to purple)
   - Navigation links: Home, Portfolio Builder, Mock Interviewer (coming soon badge), Resume Optimizer (coming soon badge)
   - Subtle backdrop blur effect
   - Animated underline on hover

2. HERO SECTION (full viewport height)
   - Animated gradient mesh background (use CSS gradients with multiple colors: #6366f1, #8b5cf6, #ec4899, #f97316 shifting positions)
   - Main headline: "Transform Your Resume Into An Unforgettable Portfolio"
   - Headline should have animated gradient text effect
   - Subheadline: "AI-powered tools to accelerate your career journey. Upload your resume, choose a stunning template, and download your professional portfolio in seconds."
   - CTA button: "Create Your Portfolio Now →" with glow effect, scale on hover, and animated gradient border
   - Add 3-5 floating geometric shapes (circles, rounded squares) with subtle parallax effect on mouse move
   - Include animated particles/dots in the background (subtle, not distracting)

3. FEATURES SECTION (3 cards in a grid)
   - Each card should have:
     - Glass-morphism effect (backdrop-blur with semi-transparent background)
     - Animated gradient border that glows on hover
     - 3D tilt effect on hover (use transform: perspective)
     - Animated icon (use lucide-react icons)
     - Status badge for "Coming Soon" items (floating, pulsing badge)

   Feature 1: Portfolio Builder (ACTIVE)
   - Icon: Sparkles or Wand
   - Title: "AI Portfolio Generator"
   - Description: "Upload your resume and let AI transform it into a stunning portfolio website. Choose from award-winning templates designed to impress."
   - Button: "Try It Now" (gradient button, links to /portfolio)

   Feature 2: Mock Interviewer (COMING SOON)
   - Icon: MessageSquare or Mic
   - Title: "AI Interview Coach"
   - Description: "Practice interviews with AI and get real-time feedback on your answers, body language, and confidence."
   - Coming Soon badge with subtle pulse animation

   Feature 3: Resume Optimizer (COMING SOON)
   - Icon: Target or CheckCircle
   - Title: "ATS Resume Optimizer"
   - Description: "Get AI-powered suggestions to make your resume ATS-friendly and increase your chances of landing interviews."
   - Coming Soon badge with subtle pulse animation

4. SCROLL ANIMATIONS
   - Hero section elements fade in and slide up on page load
   - Feature cards animate in on scroll (stagger the animations)
   - Parallax effect on floating shapes in hero

5. FOOTER
   - Simple, elegant footer with dark gradient background
   - Text: "Built with AI • Powered by Claude"
   - Social links (GitHub icon)

ANIMATION REQUIREMENTS:
- Use Framer Motion for all animations
- Smooth spring animations (not linear)
- Stagger children animations for feature cards
- Add subtle hover interactions everywhere
- Page load sequence should feel choreographed

COLOR PALETTE:
- Primary: #6366f1 (Indigo)
- Accent: #8b5cf6 (Purple)
- Highlight: #ec4899 (Pink)
- Warm: #f97316 (Orange)
- Background: #0f172a (Dark slate)
- Glass cards: rgba(255, 255, 255, 0.1) with backdrop-blur-xl

TYPOGRAPHY:
- Headlines: font-bold with gradient text
- Body: font-normal, text-gray-300
- Use font-inter or font-sans

CONSTRAINTS:
- Must be fully responsive (mobile-first)
- Use TypeScript with proper typing
- Export as default from app/page.tsx
- Include 'use client' directive for client-side animations
- Keep all styling inline with Tailwind classes
- Install framer-motion and lucide-react if not present

SCOPE:
- Create ONLY the landing page (app/page.tsx)
- Do NOT modify any other files
- Include Link imports from next/link for navigation

OUTPUT:
Generate complete, production-ready code with all animations, interactions, and responsive design implemented.
```

---

# PROMPT 2: Portfolio Builder Page (Upload + Template Selection)

## Copy-Paste This Into v0.dev or Lovable:

```
Create a stunning Portfolio Builder page for an AI-powered portfolio generator.

TECH STACK:
- Next.js 14 with App Router
- TypeScript
- Tailwind CSS 3.4
- Framer Motion for animations
- react-dropzone for file uploads
- React 18

DESIGN STYLE:
- Fun, playful, and futuristic
- Award-winning level polish
- Glass-morphism cards
- Animated interactions
- Celebration moments (confetti on success)
- Mobile-first responsive

HIGH-LEVEL GOAL:
Create app/portfolio/page.tsx that handles:
1. Resume file upload (drag & drop)
2. Template selection
3. Generation process with loading states
4. Success state with download

DETAILED INSTRUCTIONS:

1. PAGE LAYOUT
   - Full-screen gradient mesh background (similar to landing page but lighter)
   - Max-width container (max-w-5xl mx-auto)
   - Padding and spacing for mobile-first

2. HEADER SECTION
   - Title: "Create Your Portfolio" with animated gradient text
   - Subtitle: "Upload your resume, pick a template, and watch the magic happen ✨"
   - Breadcrumb or back link to home page

3. FILE UPLOAD SECTION (Card 1)
   - Glass-morphism card with glow border
   - Use react-dropzone for drag & drop
   - IDLE STATE:
     - Large dashed border with animated dash offset (rotating dashes)
     - Upload icon (cloud with arrow) that bounces subtly
     - Text: "Drag your resume here or click to browse"
     - Subtext: "Supports PDF & DOCX • Max 5MB"

   - DRAG ACTIVE STATE:
     - Border turns solid with glow effect
     - Background color shifts (scale up card slightly)
     - Icon scales and glows
     - Text: "Drop it like it's hot! 🔥"

   - FILE SELECTED STATE:
     - Show file name with checkmark icon
     - File size display
     - Animated green glow border
     - Remove button (X icon) with hover effect
     - Success confetti animation (brief burst)

4. TEMPLATE SELECTION SECTION (Card 2)
   - Only show after file is uploaded
   - Animate in with slide up + fade
   - Title: "Choose Your Template"
   - Grid of 2-3 template cards with:
     - Miniature preview (colored gradient box representing style)
     - Template name with badge (e.g., "POPULAR" for modern)
     - 3D hover effect (perspective tilt)
     - Animated border on hover
     - Checkmark when selected
     - Smooth scale animation on click

   Template Options:
   - "Creative Burst" (colorful, fun, gradient-heavy)
   - "Minimalist Pro" (clean, black/white, elegant)
   - "Futuristic Glow" (neon accents, dark mode, sci-fi)

5. GENERATE BUTTON
   - Large, prominent CTA button
   - Gradient background with animated shimmer effect
   - Text: "Generate My Portfolio →"
   - Disabled state (gray, no hover) until file + template selected
   - On click: scale down slightly, then trigger loading state
   - Glow pulse effect when enabled

6. LOADING STATE (Full Card)
   - Replace entire form with loading card
   - Animated progress bar (0% → 100% over 20-30 seconds)
   - Playful loading messages that rotate every 5 seconds:
     - "Analyzing your resume... 🔍"
     - "Sprinkling AI magic... ✨"
     - "Designing your portfolio... 🎨"
     - "Adding finishing touches... 🎭"
   - Animated illustration (use CSS animation or lottie)
   - Particle effects around the progress bar

7. SUCCESS STATE (Full Card)
   - Large confetti burst animation using canvas-confetti
   - Success checkmark icon with scale-in animation
   - Title: "Your Portfolio is Ready! 🎉"
   - Preview section showing extracted data:
     - Name (large, bold)
     - Skills as animated pills (fade in one by one)
     - Experience count
     - Projects count
   - Two buttons:
     - "Download Portfolio" (primary, gradient, glow)
     - "Create Another" (secondary, outline)

8. ERROR STATE (Toast or Card)
   - Red-themed card with error icon
   - Error message
   - "Try Again" button
   - Shake animation on error appear

API INTEGRATION:
- POST to http://localhost:8000/api/portfolio/generate
- FormData with: file, template_style
- Response: { portfolio_id, portfolio: {...} }
- Download: http://localhost:8000/api/portfolio/download/{portfolio_id}

STATE MANAGEMENT:
- Use React useState for:
  - selectedFile (File | null)
  - selectedTemplate (string | null)
  - isLoading (boolean)
  - portfolioData (object | null)
  - error (string | null)

ANIMATION REQUIREMENTS:
- All state transitions should be smooth with Framer Motion
- Use AnimatePresence for enter/exit animations
- Stagger animations for lists (skills, etc.)
- Add spring physics to interactions
- Confetti on file upload and success

COLOR PALETTE:
- Same as landing page
- Add success green: #10b981
- Add error red: #ef4444

CONSTRAINTS:
- Must be fully responsive
- Use TypeScript
- Export as default from app/portfolio/page.tsx
- Include 'use client' directive
- Use react-dropzone for uploads
- Install canvas-confetti for celebration

SCOPE:
- Create ONLY app/portfolio/page.tsx
- Do NOT modify other files
- Assume API endpoints exist and are functional

OUTPUT:
Generate complete, production-ready code with all animations, state management, and error handling implemented.
```

---

# PROMPT 3: Portfolio HTML Template - "Creative Burst"

## Copy-Paste This Into v0.dev or Lovable:

```
Create a standalone HTML portfolio template file that is award-winning, creative, and fun.

TEMPLATE TYPE: Single-page HTML portfolio (self-contained, no external dependencies except Google Fonts)

DESIGN STYLE:
- Creative artistic showcase
- Playful and fun
- Colorful gradient mesh backgrounds
- Smooth scroll animations
- Glass-morphism sections
- Mobile-first responsive

HIGH-LEVEL GOAL:
Create a Jinja2 HTML template (backend/templates/creative.html) that renders a stunning portfolio from structured data.

DETAILED INSTRUCTIONS:

1. DOCUMENT STRUCTURE
   - HTML5 doctype
   - Responsive meta tags
   - Google Fonts: Inter + Plus Jakarta Sans
   - All CSS inline in <style> tag (500-800 lines)
   - All JS inline in <script> tag for scroll animations
   - Jinja2 variables for dynamic content

2. HERO SECTION
   - Full viewport height
   - Animated gradient mesh background (4-5 colors: orange, pink, purple, blue, teal)
   - Profile photo (circular, with animated gradient border, scale on hover)
   - Name as large headline with text gradient
   - Title/Role with animated typing effect or fade-in
   - Animated scroll indicator (bouncing arrow)
   - Floating emoji or icons related to the person's field

3. ABOUT SECTION
   - Glass-morphism card
   - About text with proper typography
   - Animated underline for section title
   - Contact links as animated buttons (email, LinkedIn, GitHub)
   - Links should have hover effects (glow, scale)

4. SKILLS SECTION
   - Grid of skill pills/badges
   - Each skill has:
     - Gradient background (different color per skill)
     - Scale animation on page scroll-in
     - Hover effect (lift, glow shadow)
   - Stagger animation (appear one by one)

5. EXPERIENCE SECTION
   - Timeline layout (vertical line with dots)
   - Each experience as a card:
     - Glass-morphism effect
     - Company logo placeholder (gradient circle)
     - Job title (bold)
     - Company name (lighter weight)
     - Date range
     - Description with bullet points
   - Animated line that "draws" as you scroll
   - Cards slide in from alternating sides

6. PROJECTS SECTION
   - Grid layout (2-3 columns on desktop, 1 on mobile)
   - Each project card:
     - Hover 3D tilt effect
     - Gradient border
     - Project title
     - Description
     - Tech stack as small badges
     - Link button with arrow icon
   - Cards fade in and scale on scroll

7. EDUCATION SECTION (if present)
   - Horizontal cards
   - School name, degree, date
   - Animated icons (graduation cap)

8. FOOTER
   - Dark gradient background
   - Social links as icon buttons
   - Copyright text
   - "Made with AI" badge

CSS REQUIREMENTS:
- Use CSS custom properties for colors
- Smooth scroll behavior
- All animations using @keyframes and transitions
- Glass-morphism: backdrop-filter: blur(10px)
- Gradient mesh backgrounds using large radial gradients
- Responsive breakpoints (@media queries)

COLOR PALETTE:
- Primary: #f97316 (Orange)
- Secondary: #ec4899 (Pink)
- Accent: #8b5cf6 (Purple)
- Cool: #06b6d4 (Cyan)
- Dark: #0f172a (Slate)
- Light: #f8fafc (Almost white)

JAVASCRIPT REQUIREMENTS:
- Intersection Observer for scroll animations
- Add 'visible' class when elements enter viewport
- Smooth parallax effect on hero section
- Optional: cursor trail effect

JINJA2 VARIABLES:
{{ portfolio.contact.name }}
{{ portfolio.contact.email }}
{{ portfolio.contact.phone }}
{{ portfolio.contact.linkedin }}
{{ portfolio.contact.github }}
{{ portfolio.about }}
{{ portfolio.skills }} (list)
{{ portfolio.experience }} (list of dicts: title, company, date, description)
{{ portfolio.projects }} (list of dicts: title, description, technologies, url)
{{ portfolio.education }} (list of dicts: school, degree, date)

CONSTRAINTS:
- Self-contained HTML file (no external CSS/JS files)
- Must work offline (except Google Fonts)
- File size target: 15-25KB
- No JavaScript frameworks (vanilla JS only)
- Must render properly with Jinja2 variables

SCOPE:
- Create ONLY backend/templates/creative.html
- Use Jinja2 template syntax for variables
- Include fallbacks for missing data

OUTPUT:
Generate a complete, production-ready HTML template with all styling, animations, and responsive design inline.
```

---

# PROMPT 4: Portfolio HTML Template - "Futuristic Glow"

## Copy-Paste This Into v0.dev or Lovable:

```
Create a standalone HTML portfolio template with a futuristic, sci-fi aesthetic.

TEMPLATE TYPE: Single-page HTML portfolio (self-contained)

DESIGN STYLE:
- Futuristic / cyberpunk / sci-fi
- Dark mode with neon accents
- Glowing borders and text
- Grid patterns in background
- Minimalist but high-tech
- Mobile-first responsive

HIGH-LEVEL GOAL:
Create a Jinja2 HTML template (backend/templates/futuristic.html) with a cutting-edge, tech-forward design.

DETAILED INSTRUCTIONS:

1. DOCUMENT STRUCTURE
   - HTML5 doctype
   - Dark color scheme (#0a0a0a background)
   - Google Fonts: Orbitron (headers) + Inter (body)
   - All CSS inline in <style> tag
   - All JS inline for animations
   - Jinja2 variables for dynamic content

2. HERO SECTION
   - Full viewport height
   - Animated grid background (CSS grid pattern with glow)
   - Scanline effect (subtle horizontal moving line)
   - Name with neon text effect (text-shadow glow)
   - Glitch text animation on load
   - Animated cursor/caret after name
   - Geometric shapes with animated borders

3. ABOUT SECTION
   - Box with glowing cyan/green border
   - Typewriter effect for about text
   - Contact buttons with neon outline
   - Hover effect: fill with neon color

4. SKILLS SECTION
   - Terminal/console aesthetic
   - Skills displayed as code output:
     > Loading skills...
     > Python [████████] 95%
     > JavaScript [██████░░] 80%
   - Animated progress bars with glow
   - Blinking cursor at end

5. EXPERIENCE SECTION
   - Cards with glowing borders (cyan/magenta)
   - Hexagon bullet points
   - Hover effect: border glow intensifies
   - Date displayed as digital clock format

6. PROJECTS SECTION
   - Cards look like holographic panels
   - Project title with glowing underline
   - Tech stack as glowing badges
   - Hover: 3D lift with stronger glow shadow

7. BACKGROUND EFFECTS
   - Animated grid pattern
   - Subtle particle system (stars or dots)
   - Scanline overlay
   - Vignette effect on edges

8. FOOTER
   - Neon divider line
   - Social icons with glow effect
   - "SYSTEM ONLINE" status indicator

CSS REQUIREMENTS:
- Dark background: #0a0a0a
- Neon colors: #00ffff (cyan), #ff00ff (magenta), #00ff00 (green)
- Box-shadow for glow effects
- Text-shadow for neon text
- Border animations (animated border-image or pseudo-elements)

JAVASCRIPT REQUIREMENTS:
- Typewriter effect for hero text
- Scroll-triggered animations
- Optional: Matrix rain effect in background (subtle)

COLOR PALETTE:
- Background: #0a0a0a (Pure dark)
- Primary Neon: #00ffff (Cyan)
- Secondary Neon: #ff00ff (Magenta)
- Accent: #00ff00 (Green)
- Text: #e0e0e0 (Light gray)

JINJA2 VARIABLES:
(Same as Creative Burst template)

CONSTRAINTS:
- Self-contained HTML file
- Must work offline except fonts
- File size target: 12-20KB
- No external frameworks

SCOPE:
- Create ONLY backend/templates/futuristic.html
- Use Jinja2 template syntax

OUTPUT:
Generate complete HTML template with futuristic neon aesthetic.
```

---

# 🚀 USAGE INSTRUCTIONS

1. **Copy each prompt** into v0.dev or Lovable (one at a time)
2. **Review generated code** - AI will give you production-ready React/HTML
3. **Test in your local environment**
4. **Iterate** - Ask the AI tool to make adjustments if needed
5. **Deploy** - Code should be ready to commit

## Expected Timeline:
- Prompt 1 (Landing): 5-10 mins
- Prompt 2 (Portfolio Builder): 10-15 mins
- Prompt 3 (Creative Template): 10-15 mins
- Prompt 4 (Futuristic Template): 10-15 mins

**Total: ~1 hour to completely transform the UI**

---

## Notes:
- All prompts follow best practices for AI code generation
- Each prompt is self-contained and production-ready
- Designs are mobile-first and fully responsive
- All animations use performance-optimized techniques
- Code will be TypeScript-safe and properly typed
