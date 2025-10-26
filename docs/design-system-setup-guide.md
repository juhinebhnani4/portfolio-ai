# Portfolio AI - Design System Setup Guide

**Version:** 1.0
**Date:** 2025-10-26
**Author:** Sally (UX Expert)

---

## Overview

This guide will help you implement the Portfolio AI design system using **Tailwind CSS** with **Shadcn/ui** components. This combination provides a modern, accessible, and performant foundation for our modern minimalist aesthetic.

---

## Table of Contents

1. [Prerequisites](#prerequisites)
2. [Initial Setup](#initial-setup)
3. [Tailwind Configuration](#tailwind-configuration)
4. [Shadcn/ui Integration](#shadcnui-integration)
5. [Custom Theme Configuration](#custom-theme-configuration)
6. [Component Library Setup](#component-library-setup)
7. [Typography System](#typography-system)
8. [Icon Library Setup](#icon-library-setup)
9. [Animation Utilities](#animation-utilities)
10. [Storybook Setup](#storybook-setup)
11. [Testing the Design System](#testing-the-design-system)

---

## Prerequisites

Ensure you have the following installed:

- **Node.js:** v18+ (LTS recommended)
- **Package Manager:** npm, yarn, or pnpm
- **Framework:** React 18+ (Next.js 14+ recommended)
- **TypeScript:** For type safety

---

## Initial Setup

### 1. Create Next.js Project (if not already created)

```bash
npx create-next-app@latest portfolio-ai --typescript --tailwind --app --src-dir
cd portfolio-ai
```

Answer the prompts:
- TypeScript: **Yes**
- ESLint: **Yes**
- Tailwind CSS: **Yes**
- `src/` directory: **Yes**
- App Router: **Yes**
- Import alias: **@/*** (default)

### 2. Install Core Dependencies

```bash
npm install clsx tailwind-merge class-variance-authority
npm install lucide-react
npm install @radix-ui/react-slot
npm install framer-motion
```

**Explanation:**
- `clsx` & `tailwind-merge`: For conditional class merging
- `class-variance-authority`: For component variants
- `lucide-react`: Icon library
- `@radix-ui/react-slot`: Primitive for Shadcn components
- `framer-motion`: Advanced animations

---

## Tailwind Configuration

### 1. Update `tailwind.config.ts`

Replace the content with our custom theme:

```typescript
import type { Config } from "tailwindcss";

const config: Config = {
  darkMode: ["class"],
  content: [
    "./src/pages/**/*.{js,ts,jsx,tsx,mdx}",
    "./src/components/**/*.{js,ts,jsx,tsx,mdx}",
    "./src/app/**/*.{js,ts,jsx,tsx,mdx}",
  ],
  theme: {
    container: {
      center: true,
      padding: "2rem",
      screens: {
        "2xl": "1400px",
      },
    },
    extend: {
      colors: {
        border: "hsl(var(--border))",
        input: "hsl(var(--input))",
        ring: "hsl(var(--ring))",
        background: "hsl(var(--background))",
        foreground: "hsl(var(--foreground))",
        primary: {
          DEFAULT: "#2563EB",
          dark: "#1E40AF",
          light: "#DBEAFE",
          foreground: "#FFFFFF",
        },
        secondary: {
          DEFAULT: "#64748B",
          foreground: "#FFFFFF",
        },
        accent: {
          DEFAULT: "#8B5CF6",
          foreground: "#FFFFFF",
        },
        success: {
          DEFAULT: "#10B981",
          foreground: "#FFFFFF",
        },
        warning: {
          DEFAULT: "#F59E0B",
          foreground: "#FFFFFF",
        },
        error: {
          DEFAULT: "#EF4444",
          foreground: "#FFFFFF",
        },
        neutral: {
          50: "#F8FAFC",
          100: "#F1F5F9",
          200: "#E2E8F0",
          400: "#94A3B8",
          600: "#475569",
          900: "#0F172A",
        },
        destructive: {
          DEFAULT: "#EF4444",
          foreground: "#FFFFFF",
        },
        muted: {
          DEFAULT: "#F1F5F9",
          foreground: "#64748B",
        },
        popover: {
          DEFAULT: "#FFFFFF",
          foreground: "#0F172A",
        },
        card: {
          DEFAULT: "#FFFFFF",
          foreground: "#0F172A",
        },
      },
      borderRadius: {
        lg: "12px",
        md: "8px",
        sm: "6px",
      },
      fontFamily: {
        sans: ["Inter", "sans-serif"],
        heading: ["Plus Jakarta Sans", "sans-serif"],
        mono: ["JetBrains Mono", "monospace"],
      },
      fontSize: {
        "h1": ["3rem", { lineHeight: "1.2", letterSpacing: "-0.02em", fontWeight: "700" }],
        "h2": ["2.25rem", { lineHeight: "1.3", letterSpacing: "-0.01em", fontWeight: "700" }],
        "h3": ["1.5rem", { lineHeight: "1.4", letterSpacing: "-0.01em", fontWeight: "600" }],
        "h4": ["1.25rem", { lineHeight: "1.4", fontWeight: "600" }],
        "body-lg": ["1.125rem", { lineHeight: "1.6" }],
        "body": ["1rem", { lineHeight: "1.6" }],
        "body-sm": ["0.875rem", { lineHeight: "1.5" }],
        "caption": ["0.75rem", { lineHeight: "1.4", letterSpacing: "0.02em" }],
      },
      spacing: {
        "1": "4px",
        "2": "8px",
        "3": "12px",
        "4": "16px",
        "6": "24px",
        "8": "32px",
        "12": "48px",
        "16": "64px",
        "24": "96px",
      },
      boxShadow: {
        sm: "0 1px 2px rgba(0, 0, 0, 0.05)",
        DEFAULT: "0 4px 6px rgba(0, 0, 0, 0.07)",
        md: "0 4px 6px rgba(0, 0, 0, 0.07)",
        lg: "0 10px 15px rgba(0, 0, 0, 0.1)",
        xl: "0 20px 25px rgba(0, 0, 0, 0.15)",
      },
      keyframes: {
        "accordion-down": {
          from: { height: "0" },
          to: { height: "var(--radix-accordion-content-height)" },
        },
        "accordion-up": {
          from: { height: "var(--radix-accordion-content-height)" },
          to: { height: "0" },
        },
        "fade-in": {
          from: { opacity: "0" },
          to: { opacity: "1" },
        },
        "slide-in": {
          from: { transform: "translateY(-10px)", opacity: "0" },
          to: { transform: "translateY(0)", opacity: "1" },
        },
        shimmer: {
          "0%": { backgroundPosition: "-200% 0" },
          "100%": { backgroundPosition: "200% 0" },
        },
      },
      animation: {
        "accordion-down": "accordion-down 0.3s ease-in-out",
        "accordion-up": "accordion-up 0.3s ease-in-out",
        "fade-in": "fade-in 0.3s ease-out",
        "slide-in": "slide-in 0.3s ease-out",
        "shimmer": "shimmer 1.5s ease-in-out infinite",
      },
    },
  },
  plugins: [require("tailwindcss-animate")],
};

export default config;
```

### 2. Install Tailwind Animate Plugin

```bash
npm install tailwindcss-animate
```

### 3. Update Global CSS (`src/app/globals.css`)

```css
@tailwind base;
@tailwind components;
@tailwind utilities;

/* Import Google Fonts */
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@600;700&family=JetBrains+Mono:wght@400&display=swap');

@layer base {
  :root {
    --background: 0 0% 100%;
    --foreground: 222 47% 11%;
    --border: 214 32% 91%;
    --input: 214 32% 91%;
    --ring: 221 83% 53%;
  }

  * {
    @apply border-border;
  }

  body {
    @apply bg-neutral-50 text-neutral-900 font-sans;
    font-feature-settings: "rlig" 1, "calt" 1;
  }

  h1, h2, h3, h4, h5, h6 {
    @apply font-heading;
  }

  /* Reduced Motion Support */
  @media (prefers-reduced-motion: reduce) {
    *,
    *::before,
    *::after {
      animation-duration: 0.01ms !important;
      animation-iteration-count: 1 !important;
      transition-duration: 0.01ms !important;
    }
  }

  /* Focus Visible Styles */
  *:focus-visible {
    @apply outline-none ring-2 ring-primary ring-offset-2;
  }

  /* Selection Colors */
  ::selection {
    @apply bg-primary-light text-primary-dark;
  }
}

@layer utilities {
  /* Custom utility classes */
  .text-balance {
    text-wrap: balance;
  }
}
```

---

## Shadcn/ui Integration

### 1. Initialize Shadcn/ui

```bash
npx shadcn-ui@latest init
```

Answer the prompts:
- Style: **Default**
- Base color: **Slate**
- CSS variables: **Yes**

### 2. Create Utility File (`src/lib/utils.ts`)

```typescript
import { type ClassValue, clsx } from "clsx";
import { twMerge } from "tailwind-merge";

export function cn(...inputs: ClassValue[]) {
  return twMerge(clsx(inputs));
}
```

### 3. Install Core Shadcn Components

```bash
npx shadcn-ui@latest add button
npx shadcn-ui@latest add input
npx shadcn-ui@latest add card
npx shadcn-ui@latest add dialog
npx shadcn-ui@latest add toast
npx shadcn-ui@latest add tooltip
npx shadcn-ui@latest add tabs
npx shadcn-ui@latest add progress
npx shadcn-ui@latest add badge
npx shadcn-ui@latest add accordion
```

---

## Custom Theme Configuration

### Create Theme Provider (`src/components/theme-provider.tsx`)

```typescript
"use client";

import * as React from "react";

type Theme = "light" | "dark" | "system";

type ThemeProviderProps = {
  children: React.ReactNode;
  defaultTheme?: Theme;
  storageKey?: string;
};

type ThemeProviderState = {
  theme: Theme;
  setTheme: (theme: Theme) => void;
};

const ThemeProviderContext = React.createContext<ThemeProviderState | undefined>(
  undefined
);

export function ThemeProvider({
  children,
  defaultTheme = "light",
  storageKey = "portfolio-ai-theme",
  ...props
}: ThemeProviderProps) {
  const [theme, setTheme] = React.useState<Theme>(defaultTheme);

  React.useEffect(() => {
    const root = window.document.documentElement;
    root.classList.remove("light", "dark");
    root.classList.add(theme === "system" ? "light" : theme);
  }, [theme]);

  const value = {
    theme,
    setTheme: (theme: Theme) => {
      localStorage.setItem(storageKey, theme);
      setTheme(theme);
    },
  };

  return (
    <ThemeProviderContext.Provider {...props} value={value}>
      {children}
    </ThemeProviderContext.Provider>
  );
}

export const useTheme = () => {
  const context = React.useContext(ThemeProviderContext);
  if (context === undefined)
    throw new Error("useTheme must be used within a ThemeProvider");
  return context;
};
```

### Wrap App with Provider (`src/app/layout.tsx`)

```typescript
import { ThemeProvider } from "@/components/theme-provider";
import { Toaster } from "@/components/ui/toaster";

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en" suppressHydrationWarning>
      <body>
        <ThemeProvider defaultTheme="light" storageKey="portfolio-ai-theme">
          {children}
          <Toaster />
        </ThemeProvider>
      </body>
    </html>
  );
}
```

---

## Component Library Setup

### Create Custom Components Directory

```
src/components/
├── ui/              # Shadcn components (auto-generated)
├── custom/          # Custom Portfolio AI components
│   ├── Header.tsx
│   ├── Footer.tsx
│   ├── PortfolioCard.tsx
│   ├── TemplateCard.tsx
│   ├── FileUpload.tsx
│   └── ...
└── theme-provider.tsx
```

### Example Custom Component: `PortfolioCard.tsx`

```typescript
"use client";

import { Card, CardContent, CardFooter, CardHeader } from "@/components/ui/card";
import { Button } from "@/components/ui/button";
import { Badge } from "@/components/ui/badge";
import { Edit, Eye, Download, Trash2 } from "lucide-react";
import { cn } from "@/lib/utils";

interface PortfolioCardProps {
  title: string;
  template: string;
  lastEdited: string;
  status: "draft" | "published";
  thumbnailUrl?: string;
  onEdit?: () => void;
  onPreview?: () => void;
  onExport?: () => void;
  onDelete?: () => void;
  className?: string;
}

export function PortfolioCard({
  title,
  template,
  lastEdited,
  status,
  thumbnailUrl,
  onEdit,
  onPreview,
  onExport,
  onDelete,
  className,
}: PortfolioCardProps) {
  return (
    <Card
      className={cn(
        "group relative overflow-hidden transition-all hover:shadow-lg hover:-translate-y-1",
        className
      )}
    >
      {/* Thumbnail */}
      <div className="aspect-video w-full bg-neutral-100 overflow-hidden">
        {thumbnailUrl ? (
          <img
            src={thumbnailUrl}
            alt={`${title} preview`}
            className="w-full h-full object-cover"
          />
        ) : (
          <div className="w-full h-full flex items-center justify-center text-neutral-400">
            No preview
          </div>
        )}
      </div>

      <CardHeader className="space-y-2">
        <div className="flex items-start justify-between gap-2">
          <h3 className="font-heading text-h4 line-clamp-1">{title}</h3>
          <Badge variant={status === "published" ? "default" : "secondary"}>
            {status}
          </Badge>
        </div>
        <div className="flex items-center gap-2 text-body-sm text-neutral-600">
          <Badge variant="outline" className="text-xs">
            {template}
          </Badge>
          <span>•</span>
          <span>{lastEdited}</span>
        </div>
      </CardHeader>

      <CardFooter className="gap-2">
        <Button
          size="sm"
          variant="default"
          onClick={onEdit}
          className="flex-1"
        >
          <Edit className="w-4 h-4 mr-2" />
          Edit
        </Button>
        <Button size="sm" variant="outline" onClick={onPreview}>
          <Eye className="w-4 h-4" />
        </Button>
        <Button size="sm" variant="outline" onClick={onExport}>
          <Download className="w-4 h-4" />
        </Button>
        <Button size="sm" variant="outline" onClick={onDelete}>
          <Trash2 className="w-4 h-4" />
        </Button>
      </CardFooter>
    </Card>
  );
}
```

---

## Typography System

### Create Typography Components (`src/components/ui/typography.tsx`)

```typescript
import { cn } from "@/lib/utils";
import React from "react";

export const H1 = React.forwardRef<
  HTMLHeadingElement,
  React.HTMLAttributes<HTMLHeadingElement>
>(({ className, ...props }, ref) => (
  <h1
    ref={ref}
    className={cn("text-h1 font-heading", className)}
    {...props}
  />
));
H1.displayName = "H1";

export const H2 = React.forwardRef<
  HTMLHeadingElement,
  React.HTMLAttributes<HTMLHeadingElement>
>(({ className, ...props }, ref) => (
  <h2
    ref={ref}
    className={cn("text-h2 font-heading", className)}
    {...props}
  />
));
H2.displayName = "H2";

export const H3 = React.forwardRef<
  HTMLHeadingElement,
  React.HTMLAttributes<HTMLHeadingElement>
>(({ className, ...props }, ref) => (
  <h3
    ref={ref}
    className={cn("text-h3 font-heading", className)}
    {...props}
  />
));
H3.displayName = "H3";

export const Body = React.forwardRef<
  HTMLParagraphElement,
  React.HTMLAttributes<HTMLParagraphElement>
>(({ className, ...props }, ref) => (
  <p
    ref={ref}
    className={cn("text-body", className)}
    {...props}
  />
));
Body.displayName = "Body";

export const BodySmall = React.forwardRef<
  HTMLParagraphElement,
  React.HTMLAttributes<HTMLParagraphElement>
>(({ className, ...props }, ref) => (
  <p
    ref={ref}
    className={cn("text-body-sm text-neutral-600", className)}
    {...props}
  />
));
BodySmall.displayName = "BodySmall";
```

---

## Icon Library Setup

### Create Icon Wrapper (`src/components/ui/icon.tsx`)

```typescript
import { LucideIcon, LucideProps } from "lucide-react";
import { cn } from "@/lib/utils";

interface IconProps extends LucideProps {
  icon: LucideIcon;
}

export function Icon({ icon: IconComponent, className, ...props }: IconProps) {
  return (
    <IconComponent
      className={cn("w-5 h-5", className)}
      strokeWidth={2}
      {...props}
    />
  );
}
```

### Usage Example

```typescript
import { Upload, Sparkles, Download } from "lucide-react";

<Button>
  <Upload className="w-4 h-4 mr-2" />
  Upload Resume
</Button>
```

---

## Animation Utilities

### Create Animation Components (`src/components/ui/animated.tsx`)

```typescript
"use client";

import { motion } from "framer-motion";
import { cn } from "@/lib/utils";

export const FadeIn = ({
  children,
  className,
  delay = 0,
}: {
  children: React.ReactNode;
  className?: string;
  delay?: number;
}) => (
  <motion.div
    initial={{ opacity: 0 }}
    animate={{ opacity: 1 }}
    transition={{ duration: 0.3, delay, ease: "easeOut" }}
    className={className}
  >
    {children}
  </motion.div>
);

export const SlideIn = ({
  children,
  className,
  direction = "up",
}: {
  children: React.ReactNode;
  className?: string;
  direction?: "up" | "down" | "left" | "right";
}) => {
  const directionMap = {
    up: { y: 10 },
    down: { y: -10 },
    left: { x: 10 },
    right: { x: -10 },
  };

  return (
    <motion.div
      initial={{ opacity: 0, ...directionMap[direction] }}
      animate={{ opacity: 1, y: 0, x: 0 }}
      transition={{ duration: 0.3, ease: "easeOut" }}
      className={className}
    >
      {children}
    </motion.div>
  );
};

export const ScaleIn = ({
  children,
  className,
}: {
  children: React.ReactNode;
  className?: string;
}) => (
  <motion.div
    initial={{ opacity: 0, scale: 0.95 }}
    animate={{ opacity: 1, scale: 1 }}
    exit={{ opacity: 0, scale: 0.95 }}
    transition={{ duration: 0.3, ease: "easeOut" }}
    className={className}
  >
    {children}
  </motion.div>
);
```

---

## Storybook Setup

### 1. Install Storybook

```bash
npx storybook@latest init
```

### 2. Configure Storybook for Tailwind (`.storybook/preview.ts`)

```typescript
import type { Preview } from "@storybook/react";
import "../src/app/globals.css";

const preview: Preview = {
  parameters: {
    actions: { argTypesRegex: "^on[A-Z].*" },
    controls: {
      matchers: {
        color: /(background|color)$/i,
        date: /Date$/,
      },
    },
  },
};

export default preview;
```

### 3. Create Component Story (`src/components/custom/PortfolioCard.stories.tsx`)

```typescript
import type { Meta, StoryObj } from "@storybook/react";
import { PortfolioCard } from "./PortfolioCard";

const meta: Meta<typeof PortfolioCard> = {
  title: "Components/PortfolioCard",
  component: PortfolioCard,
  tags: ["autodocs"],
};

export default meta;
type Story = StoryObj<typeof PortfolioCard>;

export const Draft: Story = {
  args: {
    title: "My Portfolio",
    template: "Modern Tech",
    lastEdited: "2 hours ago",
    status: "draft",
  },
};

export const Published: Story = {
  args: {
    title: "Professional Portfolio",
    template: "Elegant Executive",
    lastEdited: "1 day ago",
    status: "published",
  },
};
```

### 4. Run Storybook

```bash
npm run storybook
```

---

## Testing the Design System

### 1. Create Test Page (`src/app/design-test/page.tsx`)

```typescript
import { Button } from "@/components/ui/button";
import { Card } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import { H1, H2, H3, Body, BodySmall } from "@/components/ui/typography";
import { Upload, Sparkles, Download } from "lucide-react";

export default function DesignTestPage() {
  return (
    <div className="container mx-auto py-12 space-y-12">
      {/* Typography */}
      <section className="space-y-4">
        <H1>Heading 1 - Typography Test</H1>
        <H2>Heading 2 - Secondary Heading</H2>
        <H3>Heading 3 - Subsection</H3>
        <Body>
          This is body text. It uses Inter font with 16px size and 1.6 line
          height for optimal readability.
        </Body>
        <BodySmall>This is small body text for captions and metadata.</BodySmall>
      </section>

      {/* Colors */}
      <section className="space-y-4">
        <H2>Color Palette</H2>
        <div className="grid grid-cols-5 gap-4">
          <div className="h-24 bg-primary rounded-md flex items-center justify-center text-white">
            Primary
          </div>
          <div className="h-24 bg-secondary rounded-md flex items-center justify-center text-white">
            Secondary
          </div>
          <div className="h-24 bg-accent rounded-md flex items-center justify-center text-white">
            Accent
          </div>
          <div className="h-24 bg-success rounded-md flex items-center justify-center text-white">
            Success
          </div>
          <div className="h-24 bg-error rounded-md flex items-center justify-center text-white">
            Error
          </div>
        </div>
      </section>

      {/* Buttons */}
      <section className="space-y-4">
        <H2>Buttons</H2>
        <div className="flex gap-4 flex-wrap">
          <Button>Primary Button</Button>
          <Button variant="secondary">Secondary Button</Button>
          <Button variant="outline">Outline Button</Button>
          <Button variant="ghost">Ghost Button</Button>
          <Button variant="destructive">Destructive Button</Button>
          <Button disabled>Disabled Button</Button>
        </div>
        <div className="flex gap-4 flex-wrap">
          <Button size="sm">Small</Button>
          <Button size="default">Default</Button>
          <Button size="lg">Large</Button>
          <Button size="icon">
            <Upload className="w-4 h-4" />
          </Button>
        </div>
      </section>

      {/* Badges */}
      <section className="space-y-4">
        <H2>Badges</H2>
        <div className="flex gap-4 flex-wrap">
          <Badge>Default</Badge>
          <Badge variant="secondary">Secondary</Badge>
          <Badge variant="outline">Outline</Badge>
          <Badge variant="destructive">Destructive</Badge>
        </div>
      </section>

      {/* Cards */}
      <section className="space-y-4">
        <H2>Cards</H2>
        <div className="grid grid-cols-3 gap-4">
          <Card className="p-6">
            <H3>Card Title</H3>
            <Body>This is a card component with some content inside.</Body>
          </Card>
          <Card className="p-6 hover:shadow-lg transition-shadow">
            <H3>Hover Card</H3>
            <Body>This card has hover effects applied.</Body>
          </Card>
          <Card className="p-6 bg-primary text-white">
            <H3>Colored Card</H3>
            <Body className="text-white">Cards can have different backgrounds.</Body>
          </Card>
        </div>
      </section>

      {/* Icons */}
      <section className="space-y-4">
        <H2>Icons</H2>
        <div className="flex gap-4">
          <Upload className="w-6 h-6" />
          <Sparkles className="w-6 h-6" />
          <Download className="w-6 h-6" />
        </div>
      </section>
    </div>
  );
}
```

### 2. Run Development Server

```bash
npm run dev
```

Visit `http://localhost:3000/design-test` to see all design system components in action.

---

## Next Steps

1. **Create remaining custom components** based on wireframes
2. **Set up accessibility testing** (axe DevTools, Lighthouse)
3. **Document component usage** in Storybook
4. **Create design tokens file** for easy theme updates
5. **Set up visual regression testing** (Chromatic or Percy)

---

## Resources

- [Tailwind CSS Documentation](https://tailwindcss.com/docs)
- [Shadcn/ui Documentation](https://ui.shadcn.com/)
- [Lucide Icons](https://lucide.dev/)
- [Framer Motion](https://www.framer.com/motion/)
- [Storybook Documentation](https://storybook.js.org/)

---

**Questions or Issues?**
Refer to the [Front-End Specification](./front-end-spec.md) for detailed design requirements.
