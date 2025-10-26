# AI Portfolio Template Generation Prompts

**Version:** 1.0
**Date:** 2025-10-26
**Author:** Sally (UX Expert)

---

## Overview

This document contains optimized AI prompts for generating portfolio website templates using AI tools like **v0.dev**, **Lovable.dev**, **Claude**, or other AI code generation tools.

Each prompt is designed to create a complete, production-ready portfolio template in the **modern minimalist** aesthetic, following the Portfolio AI design system specifications.

---

## Table of Contents

1. [Template 1: Modern Tech](#template-1-modern-tech)
2. [Template 2: Creative Portfolio](#template-2-creative-portfolio)
3. [Template 3: Business Professional](#template-3-business-professional)
4. [Template 4: Academic Scholar](#template-4-academic-scholar)
5. [Template 5: Executive Leadership](#template-5-executive-leadership)
6. [Template 6: Minimalist Monochrome](#template-6-minimalist-monochrome)
7. [Template 7: Bold & Colorful](#template-7-bold--colorful)
8. [Template 8: Dark Mode Elegant](#template-8-dark-mode-elegant)
9. [General Guidelines](#general-guidelines)
10. [Post-Generation Checklist](#post-generation-checklist)

---

## Template 1: Modern Tech

### Target Audience
Software engineers, developers, data scientists, technical professionals

### Prompt for AI Generation

```
Create a modern minimalist portfolio website template for a software engineer with the following specifications:

DESIGN STYLE:
- Modern minimalist aesthetic with clean lines
- Professional yet approachable
- Tech-focused with subtle gradients
- Primary color: #2563EB (blue)
- Accent color: #8B5CF6 (purple for tech/AI elements)
- Typography: Inter for body, Plus Jakarta Sans for headings
- Generous white space, subtle shadows

LAYOUT STRUCTURE:
1. Hero Section
   - Full-width with gradient background (subtle blue to white)
   - Large heading with name
   - Professional title/tagline
   - 2-3 sentence introduction
   - CTA button "View Projects" and "Download Resume"
   - Professional headshot (circular, 200px)

2. About Section
   - Two-column layout (60/40 split)
   - Left: Professional bio (3-4 paragraphs)
   - Right: Quick facts, skills badges
   - Background: light gray (neutral-50)

3. Projects Section
   - Grid layout (3 columns on desktop, 1 on mobile)
   - Each project card:
     - Project image/screenshot
     - Project title (h3)
     - Short description (2-3 sentences)
     - Tech stack badges
     - "View Project" and "GitHub" links
   - Hover effect: subtle lift and shadow

4. Skills Section
   - Categorized skills: Technical, Tools, Soft Skills
   - Badge-style display
   - Color-coded by category

5. Experience Section
   - Timeline layout (vertical on desktop)
   - Each experience:
     - Company name, job title
     - Date range
     - 3-4 achievement bullet points
     - Company logo (optional)

6. Contact Section
   - Centered layout
   - Email, LinkedIn, GitHub, Twitter icons
   - Simple contact form (name, email, message)
   - Background: subtle gradient

RESPONSIVE DESIGN:
- Mobile-first approach
- Breakpoints: 640px (mobile), 1024px (tablet), 1440px (desktop)
- Hamburger menu on mobile
- Stacked layout on small screens

INTERACTIONS:
- Smooth scroll navigation
- Hover effects on cards and buttons
- Form validation (real-time)
- Loading states for form submission

ACCESSIBILITY:
- WCAG 2.1 AA compliant
- Semantic HTML (header, nav, main, section, footer)
- ARIA labels for icons
- Keyboard navigation support
- Focus visible on all interactive elements

TECHNICAL REQUIREMENTS:
- Single HTML file with inline CSS and minimal JavaScript
- No external dependencies (except Google Fonts)
- Responsive images with lazy loading
- SEO optimized (meta tags, structured data)
- Performance: <50KB total size

SAMPLE CONTENT TO USE:
Name: Alex Rivera
Title: Senior Software Engineer
Bio: Passionate full-stack developer with 8+ years building scalable web applications...
Projects: Portfolio Generator, Task Management App, Weather Dashboard
Skills: JavaScript, TypeScript, React, Node.js, Python, AWS, Docker
```

---

## Template 2: Creative Portfolio

### Target Audience
Designers, artists, photographers, creative professionals

### Prompt for AI Generation

```
Design a visually striking creative portfolio template with these specifications:

DESIGN STYLE:
- Bold and artistic with modern minimalist foundation
- Visual hierarchy emphasizing portfolio work
- Primary color: #2563EB (blue)
- Accent colors: #F59E0B (orange/gold), #8B5CF6 (purple)
- Typography: Plus Jakarta Sans for headings, Inter for body
- Large, impactful imagery
- Asymmetric layouts for visual interest

LAYOUT STRUCTURE:
1. Hero Section
   - Full-screen background image with overlay
   - Large, bold name typography (80px+)
   - Animated tagline
   - Scroll indicator

2. Portfolio Grid
   - Masonry/Pinterest-style grid layout
   - Variable-sized project cards
   - Image-first presentation
   - Hover reveal: project title + category
   - Lightbox modal on click with:
     - Full project description
     - Image gallery/carousel
     - Client, date, role information
     - "Next Project" navigation

3. About Section
   - Creative layout with image and text overlap
   - Profile photo with artistic treatment
   - Personal statement (short, impactful)
   - Services/specialties icons

4. Process Section
   - Horizontal step-by-step visualization
   - Icons or illustrations for each step
   - Brief description of creative process

5. Testimonials (optional)
   - Carousel/slider
   - Client quotes with photos
   - 5-star rating display

6. Contact Section
   - Prominent "Let's Work Together" CTA
   - Contact form with creative styling
   - Social media links with hover animations

INTERACTIONS:
- Parallax scrolling effects (subtle)
- Image hover effects (zoom, overlay)
- Smooth page transitions
- Animated section reveals on scroll
- Cursor effects (custom cursor design)

RESPONSIVE DESIGN:
- Masonry grid adapts to screen size
- Touch-friendly on mobile
- Simplified animations on mobile for performance

ACCESSIBILITY:
- Alt text for all portfolio images
- Keyboard navigation for lightbox
- Sufficient color contrast
- Reduced motion support

TECHNICAL REQUIREMENTS:
- HTML/CSS with minimal vanilla JavaScript
- CSS Grid and Flexbox for layouts
- Intersection Observer for scroll animations
- Optimized images (WebP with fallbacks)

SAMPLE CONTENT:
Name: Jordan Kim
Title: Creative Designer & Visual Storyteller
Projects: Brand Identity for TechCo, Editorial Design for Magazine, Album Cover Art
Services: Branding, Illustration, Typography, Web Design
Process: Discover → Ideate → Design → Refine → Deliver
```

---

## Template 3: Business Professional

### Target Audience
Consultants, business analysts, project managers, corporate professionals

### Prompt for AI Generation

```
Create a professional, corporate-style portfolio template with these specifications:

DESIGN STYLE:
- Clean, professional, trustworthy
- Corporate aesthetic with modern touch
- Primary color: #2563EB (navy blue)
- Secondary color: #64748B (slate gray)
- Accent: #10B981 (green for success/results)
- Typography: Plus Jakarta Sans for headings, Inter for body
- Structured, grid-based layouts
- Subtle, professional imagery

LAYOUT STRUCTURE:
1. Hero Section
   - Professional headshot (left-aligned)
   - Name and title (large, clear)
   - Elevator pitch (2-3 sentences)
   - Key metrics (years experience, projects completed, etc.)
   - CTA: "Download Resume" and "Schedule Consultation"

2. Expertise Section
   - 3-column grid
   - Service/expertise cards with:
     - Icon
     - Service name
     - Brief description
     - "Learn More" link

3. Case Studies/Projects
   - Two-column alternating layout
   - Each case study:
     - Client/project name
     - Challenge/objective
     - Solution approach
     - Results/impact (with metrics)
     - Visual (chart, screenshot, or image)

4. Professional Experience
   - Timeline or tabbed interface
   - Each position:
     - Company name and logo
     - Title and dates
     - Key responsibilities
     - Achievements with quantifiable results

5. Certifications & Education
   - Badge/card display
   - Institution logos
   - Credentials and dates

6. Testimonials
   - Professional recommendations
   - Client logos
   - Pull quotes with attribution

7. Contact Section
   - Professional contact form
   - Email signature style contact info
   - LinkedIn and professional networks
   - Calendar integration (optional)

INTERACTIONS:
- Smooth, professional transitions
- Tabbed content for long sections
- Accordion for FAQs (if included)
- Subtle hover effects
- No flashy animations

RESPONSIVE DESIGN:
- Professional appearance on all devices
- Sidebar navigation on desktop
- Clean mobile menu

ACCESSIBILITY:
- High contrast for readability
- Clear heading hierarchy
- Professional, readable fonts
- Screen reader friendly

TECHNICAL REQUIREMENTS:
- Single HTML file
- Print-friendly CSS
- Professional color scheme
- Fast loading (<2s)

SAMPLE CONTENT:
Name: Taylor Anderson
Title: Business Consultant & Strategy Advisor
Tagline: Helping businesses scale with data-driven strategies
Expertise: Business Strategy, Process Optimization, Change Management
Experience: 12+ years, 50+ clients, $10M+ in cost savings delivered
Case Study: Helped RetailCo reduce operational costs by 30% through process automation
```

---

## Template 4: Academic Scholar

### Target Audience
Researchers, professors, PhD candidates, academic professionals

### Prompt for AI Generation

```
Design an academic portfolio template with scholarly aesthetic and these specifications:

DESIGN STYLE:
- Scholarly, intellectual, credible
- Classic with modern touches
- Primary color: #2563EB (academic blue)
- Secondary color: #64748B (slate)
- Accent: #0F172A (dark navy for text)
- Typography: Serif headings (Georgia or similar), Inter for body
- Clean, readable layouts prioritizing content
- Minimal distractions

LAYOUT STRUCTURE:
1. Header/Introduction
   - Professional academic photo
   - Name, credentials (PhD, etc.)
   - Institution and department
   - Research interests (tags/keywords)
   - CV download button

2. Research Interests
   - Clear section with keywords
   - Brief overview of research focus
   - Current projects

3. Publications Section
   - Organized by type (Journal Articles, Conference Papers, Books)
   - Citation style formatting (APA, MLA, or Chicago)
   - Each publication:
     - Full citation
     - Abstract (expandable)
     - PDF link, DOI link
     - Citation count (if available)
   - Filter by year, type, topic

4. Projects/Research
   - Current and past research projects
   - Each project:
     - Project title
     - Funding source
     - Collaborators
     - Status
     - Description
     - Publications resulting from project

5. Teaching
   - Courses taught
   - Syllabus links
   - Student resources

6. Academic Service
   - Peer review activity
   - Conference committees
   - Editorial boards

7. Awards & Grants
   - Chronological list
   - Grant amounts (if appropriate)

8. Contact & Collaboration
   - Office hours
   - Email (institutional)
   - Google Scholar, ORCID, ResearchGate links
   - Collaboration opportunities

INTERACTIONS:
- Expandable abstracts
- Filterable publication lists
- Search functionality
- Citation export (BibTeX)

RESPONSIVE DESIGN:
- Readable on all devices
- Print-optimized for CV sections

ACCESSIBILITY:
- Maximum readability
- Semantic HTML
- Screen reader optimized for citations

TECHNICAL REQUIREMENTS:
- SEO optimized for academic searches
- Schema.org markup for scholarly work
- Fast, lightweight

SAMPLE CONTENT:
Name: Dr. Morgan Chen, PhD
Title: Associate Professor of Computer Science
Institution: University of Technology
Research Interests: Machine Learning, Natural Language Processing, AI Ethics
Publications: 45 peer-reviewed papers, 2 books, h-index: 28
Current Project: "Bias Detection in Large Language Models" (NSF Grant #12345)
```

---

## Template 5: Executive Leadership

### Target Audience
C-suite executives, senior leaders, board members

### Prompt for AI Generation

```
Create an executive leadership portfolio with sophisticated, high-impact design:

DESIGN STYLE:
- Sophisticated, polished, authoritative
- Luxury minimalism
- Primary color: #0F172A (charcoal navy)
- Accent: #F59E0B (gold)
- Secondary: #FFFFFF (white with generous use)
- Typography: Plus Jakarta Sans for headings, Inter for body
- Large, impactful layouts
- Professional photography

LAYOUT STRUCTURE:
1. Executive Summary Hero
   - Large, professional portrait (artistic)
   - Name and title (large, elegant)
   - Current position and company
   - One-line leadership philosophy
   - Key achievements (3-4 high-level metrics)

2. Leadership Philosophy
   - Featured quote or statement
   - Video introduction (optional)
   - Core values/principles

3. Career Highlights
   - Visual timeline
   - Major positions with:
     - Company and role
     - Tenure
     - Key transformation or impact
     - Strategic initiatives led

4. Board Positions & Advisory Roles
   - Logos and names
   - Current and past
   - Industry sectors

5. Thought Leadership
   - Speaking engagements
   - Published articles/interviews
   - Media appearances
   - Book authorship (if applicable)

6. Awards & Recognition
   - High-profile awards
   - Industry recognition
   - Honorary degrees

7. Areas of Expertise
   - Strategic focus areas
   - Industry experience
   - Functional expertise

8. Contact (Discreet)
   - Executive assistant contact
   - LinkedIn (professional network)
   - Speaking inquiries form

INTERACTIONS:
- Elegant transitions
- Minimal but impactful animations
- Video embeds for talks
- Downloadable executive bio/CV

RESPONSIVE DESIGN:
- Premium experience on all devices
- Tablet-optimized for boardroom presentations

ACCESSIBILITY:
- Professional and accessible
- High contrast readability

TECHNICAL REQUIREMENTS:
- Fast, premium feel
- Video optimization
- Professional imagery

SAMPLE CONTENT:
Name: Patricia Rodriguez
Title: Chief Executive Officer
Company: Global Innovations Corp
Philosophy: "Leading through transformation, building sustainable futures"
Career: 25+ years, 5 CEO positions, $5B+ in value creation
Boards: Fortune 500 Board Member (3), Nonprofit Advisory (2)
Recognition: "Top 50 CEOs" - Business Magazine, Honorary Doctorate - MIT
```

---

## Template 6: Minimalist Monochrome

### Target Audience
Anyone preferring ultra-clean, distraction-free design

### Prompt for AI Generation

```
Design an ultra-minimalist monochrome portfolio template:

DESIGN STYLE:
- Extreme minimalism
- Black, white, and shades of gray only
- Primary: #0F172A (almost black)
- Background: #FFFFFF (white)
- Accent: #64748B (medium gray)
- Typography: Inter for all text
- Maximum white space
- No images (or minimal, grayscale only)
- Border-free design

LAYOUT STRUCTURE:
1. Hero
   - Large name (typography as design element)
   - Minimalist tagline
   - Single CTA

2. About
   - Simple paragraph
   - No photos or graphics

3. Work/Projects
   - List format (not cards)
   - Project title
   - Year
   - Brief description
   - Link

4. Skills
   - Simple list or tags
   - No graphics

5. Contact
   - Text links only
   - Email, LinkedIn
   - No form

INTERACTIONS:
- Minimal hover effects (underlines)
- No animations
- Fast, instant transitions

RESPONSIVE DESIGN:
- Same minimal design on all devices
- Perfect readability

ACCESSIBILITY:
- Maximum contrast
- Perfect for screen readers
- Keyboard-only friendly

TECHNICAL REQUIREMENTS:
- Smallest possible file size
- No images
- Pure HTML/CSS
- <10KB total

SAMPLE CONTENT:
Name: Sam Taylor
Title: Product Designer
About: I design simple, functional products.
Work: Project A (2024), Project B (2023), Project C (2022)
Contact: email@example.com, linkedin.com/in/samtaylor
```

---

## Template 7: Bold & Colorful

### Target Audience
Creatives who want to stand out, bold personalities

### Prompt for AI Generation

```
Create a bold, colorful portfolio that breaks minimalist rules tastefully:

DESIGN STYLE:
- Bold colors, but balanced
- Modern with high energy
- Primary: #2563EB (blue)
- Secondary: #F59E0B (orange)
- Accent: #8B5CF6 (purple), #10B981 (green), #EF4444 (red)
- Typography: Plus Jakarta Sans (bold weights), Inter
- Generous use of color blocks
- Playful but professional

LAYOUT STRUCTURE:
1. Hero
   - Color block background (gradient or solid)
   - Bold, large typography
   - Contrasting colors
   - Animated elements

2. About
   - Colorful card/section
   - Photo with color overlay
   - Energetic description

3. Projects
   - Each project has different accent color
   - Colorful hover states
   - Image + color block layouts

4. Skills
   - Color-coded categories
   - Vibrant badges
   - Progress bars with gradients

5. Contact
   - Bold CTA
   - Colorful form elements
   - Social icons with brand colors

INTERACTIONS:
- Smooth color transitions
- Hover effects with color shifts
- Scroll-triggered color changes
- Animated elements

RESPONSIVE DESIGN:
- Color-first on all devices
- Energy maintained on mobile

ACCESSIBILITY:
- Ensure all color combos meet contrast ratios
- Never use color alone to convey info

TECHNICAL REQUIREMENTS:
- CSS gradients and transitions
- Optimized for color rendering
- Fast despite visual richness

SAMPLE CONTENT:
Name: Riley Park
Title: Digital Creative
Tagline: Making the web more colorful, one project at a time
```

---

## Template 8: Dark Mode Elegant

### Target Audience
Tech professionals, gamers, night-mode enthusiasts

### Prompt for AI Generation

```
Design an elegant dark mode portfolio template:

DESIGN STYLE:
- Dark mode first
- Elegant, high-contrast
- Background: #0F172A (dark navy)
- Surface: #1E293B (lighter dark)
- Primary: #3B82F6 (bright blue)
- Accent: #8B5CF6 (purple), #10B981 (green)
- Text: #F8FAFC (off-white)
- Subtle gradients and glows
- Typography: Plus Jakarta Sans, Inter

LAYOUT STRUCTURE:
1. Hero
   - Dark background with subtle gradient
   - Glowing accent elements
   - Large, high-contrast typography
   - Subtle particle effects (optional)

2. About
   - Card with slight glow
   - Professional photo with border glow
   - High-contrast text

3. Projects
   - Dark cards with hover glow
   - Neon accent borders
   - Screenshots with subtle glow

4. Skills
   - Glowing progress bars
   - Icon with subtle glow effects

5. Contact
   - Dark form with focus glow
   - Glowing buttons

INTERACTIONS:
- Glow on hover
- Smooth fade transitions
- Subtle animations
- Focus glow states

RESPONSIVE DESIGN:
- Dark mode optimized for OLED
- Battery-friendly

ACCESSIBILITY:
- High contrast in dark mode
- WCAG AA compliant
- Reduced motion support

TECHNICAL REQUIREMENTS:
- Pure CSS for dark theme
- No light mode flicker
- Optimized for dark

SAMPLE CONTENT:
Name: Casey Wu
Title: Full-Stack Developer
Specialization: Building modern web experiences
```

---

## General Guidelines

### For All Templates

**Required Elements:**
1. Semantic HTML5 (header, nav, main, section, footer)
2. Responsive design (mobile-first)
3. Accessibility (WCAG 2.1 AA minimum)
4. Performance (<100KB total, <2s load time)
5. SEO optimization (meta tags, structured data)
6. Modern browsers support (last 2 versions)

**Typography:**
- Base font size: 16px minimum
- Line height: 1.5-1.6 for body text
- Headings: Clear hierarchy (H1 > H2 > H3)

**Colors:**
- Ensure 4.5:1 contrast ratio for text
- 3:1 for UI elements
- Provide hover/focus states

**Images:**
- Use placeholders (e.g., https://placehold.co/)
- Specify dimensions
- Include alt text
- Lazy loading

**Forms:**
- Accessible labels
- Validation (HTML5 + visual feedback)
- Error states
- Success states

---

## Post-Generation Checklist

After generating templates with AI, verify:

- [ ] Responsive on mobile, tablet, desktop
- [ ] All links have hover states
- [ ] Form validation works
- [ ] Accessibility: keyboard navigation works
- [ ] Accessibility: screen reader tested
- [ ] Color contrast passes WCAG AA
- [ ] Images have alt text
- [ ] Fast loading (<2s)
- [ ] No console errors
- [ ] Smooth animations (60fps)
- [ ] Print-friendly (if relevant)
- [ ] SEO meta tags present
- [ ] Structured data for portfolio items
- [ ] Works without JavaScript (progressive enhancement)
- [ ] Looks professional with real content

---

## Usage Instructions

### For v0.dev:
1. Copy the template prompt
2. Paste into v0.dev chat
3. Iterate with "Make X more minimal" or "Increase spacing"
4. Export code when satisfied

### For Lovable.dev:
1. Copy the template prompt
2. Create new project in Lovable
3. Paste prompt
4. Use iterative prompts to refine
5. Deploy or export

### For Claude/ChatGPT:
1. Copy the template prompt
2. Add: "Generate complete HTML, CSS, and minimal JavaScript for this template in a single HTML file"
3. Request iterations for specific sections
4. Test the generated code

---

## Customization Tips

**To modify a template:**
1. Change colors: Update hex codes in prompt
2. Add sections: "Add a blog section after projects"
3. Remove sections: "Remove the testimonials section"
4. Adjust layout: "Make the hero section full-screen"
5. Change typography: "Use [Font Name] instead of Inter"

---

**Next Steps:**
1. Generate 5-8 templates using these prompts
2. Test each template with real content
3. Optimize and refine
4. Add to Portfolio AI template gallery

---

**Questions?**
Refer to:
- [Front-End Specification](./front-end-spec.md) - UX requirements
- [Design System Setup Guide](./design-system-setup-guide.md) - Technical implementation
