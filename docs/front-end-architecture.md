# Portfolio AI - Front-End Architecture Specification

**Version:** 1.0
**Date:** 2025-10-26
**Author:** Sally (UX Expert)
**Status:** Draft

---

## Table of Contents

1. [Architecture Overview](#architecture-overview)
2. [Technology Stack](#technology-stack)
3. [Project Structure](#project-structure)
4. [Application Architecture](#application-architecture)
5. [State Management](#state-management)
6. [Routing & Navigation](#routing--navigation)
7. [API Integration](#api-integration)
8. [File Upload & Processing](#file-upload--processing)
9. [Real-Time Preview System](#real-time-preview-system)
10. [Authentication & Authorization](#authentication--authorization)
11. [Data Persistence](#data-persistence)
12. [Export & Deployment](#export--deployment)
13. [Performance Optimization](#performance-optimization)
14. [Security Considerations](#security-considerations)
15. [Testing Strategy](#testing-strategy)
16. [Deployment & CI/CD](#deployment--cicd)

---

## Architecture Overview

Portfolio AI is a **modern single-page application (SPA)** built with **Next.js 14+ (App Router)**, utilizing server-side rendering (SSR) for marketing pages and client-side rendering (CSR) for the application interface.

### Key Architectural Principles

1. **Component-Based Architecture** - Modular, reusable React components
2. **Server Components First** - Use Next.js Server Components where possible for performance
3. **Progressive Enhancement** - Core functionality works without JavaScript
4. **API-Driven** - Clean separation between frontend and backend via REST/GraphQL APIs
5. **Performance-First** - Code splitting, lazy loading, optimistic UI
6. **Accessibility-First** - WCAG 2.1 AA compliance built-in
7. **Type Safety** - TypeScript throughout the application

---

## Technology Stack

### Core Framework
- **Next.js 14+** - React framework with App Router
- **React 18+** - UI library with concurrent features
- **TypeScript 5+** - Type-safe development

### Styling & Design System
- **Tailwind CSS 3+** - Utility-first CSS framework
- **Shadcn/ui** - Accessible component primitives
- **Radix UI** - Unstyled, accessible component primitives
- **Framer Motion** - Advanced animations

### State Management
- **Zustand** - Lightweight state management (preferred over Redux)
- **React Query (TanStack Query)** - Server state management & caching
- **React Hook Form** - Form state & validation

### API & Data
- **Axios** - HTTP client for API requests
- **Zod** - Runtime type validation
- **SWR** (alternative to React Query) - Data fetching & caching

### File Handling
- **React Dropzone** - Drag-and-drop file uploads
- **PDF.js** - PDF parsing (client-side)
- **Mammoth.js** - DOCX parsing (client-side)

### Rich Text Editing
- **Tiptap** or **Lexical** - Rich text editor
- **React Markdown** - Markdown rendering
- **Highlight.js** - Syntax highlighting for code blocks

### Authentication
- **NextAuth.js (Auth.js)** - Authentication for Next.js
- **JWT** - Token-based authentication

### Deployment & Export
- **html2canvas** + **jsPDF** - PDF generation
- **Netlify SDK** - Netlify deployment API
- **Vercel SDK** - Vercel deployment API
- **Octokit** - GitHub API for GitHub Pages deployment

### Testing
- **Vitest** - Unit testing (faster than Jest)
- **React Testing Library** - Component testing
- **Playwright** - E2E testing
- **Axe** - Accessibility testing

### Development Tools
- **ESLint** - Linting with jsx-a11y plugin
- **Prettier** - Code formatting
- **Husky** - Git hooks
- **Lint-Staged** - Pre-commit linting
- **Storybook** - Component documentation

---

## Project Structure

```
portfolio-ai/
├── src/
│   ├── app/                          # Next.js App Router
│   │   ├── (auth)/                   # Auth group (login, signup)
│   │   │   ├── login/
│   │   │   │   └── page.tsx
│   │   │   └── signup/
│   │   │       └── page.tsx
│   │   ├── (dashboard)/              # Dashboard group (protected)
│   │   │   ├── dashboard/
│   │   │   │   └── page.tsx
│   │   │   ├── create/               # Portfolio creation flow
│   │   │   │   ├── upload/
│   │   │   │   ├── processing/
│   │   │   │   ├── preview/
│   │   │   │   └── edit/
│   │   │   └── layout.tsx
│   │   ├── (marketing)/              # Marketing pages (public)
│   │   │   ├── page.tsx              # Landing page
│   │   │   ├── examples/
│   │   │   ├── how-it-works/
│   │   │   └── pricing/
│   │   ├── api/                      # API routes
│   │   │   ├── auth/
│   │   │   ├── portfolios/
│   │   │   ├── upload/
│   │   │   ├── generate/
│   │   │   └── export/
│   │   ├── layout.tsx                # Root layout
│   │   └── globals.css               # Global styles
│   │
│   ├── components/                   # React components
│   │   ├── ui/                       # Shadcn/ui components
│   │   ├── custom/                   # Custom components
│   │   │   ├── Header.tsx
│   │   │   ├── Footer.tsx
│   │   │   ├── PortfolioCard.tsx
│   │   │   ├── TemplateCard.tsx
│   │   │   ├── FileUpload.tsx
│   │   │   ├── RichTextEditor.tsx
│   │   │   ├── PortfolioPreview.tsx
│   │   │   └── OnboardingTutorial.tsx
│   │   ├── layouts/                  # Layout components
│   │   │   ├── DashboardLayout.tsx
│   │   │   ├── EditorLayout.tsx
│   │   │   └── MarketingLayout.tsx
│   │   └── providers/                # Context providers
│   │       ├── ThemeProvider.tsx
│   │       ├── AuthProvider.tsx
│   │       └── QueryProvider.tsx
│   │
│   ├── lib/                          # Utility libraries
│   │   ├── api/                      # API client functions
│   │   │   ├── client.ts             # Axios instance
│   │   │   ├── portfolios.ts         # Portfolio API
│   │   │   ├── auth.ts               # Auth API
│   │   │   └── templates.ts          # Template API
│   │   ├── utils/                    # Utility functions
│   │   │   ├── cn.ts                 # Class name utility
│   │   │   ├── formatters.ts         # Date/text formatters
│   │   │   └── validators.ts         # Validation helpers
│   │   ├── parsers/                  # File parsers
│   │   │   ├── pdf-parser.ts
│   │   │   ├── docx-parser.ts
│   │   │   └── json-parser.ts
│   │   ├── generators/               # Export generators
│   │   │   ├── html-generator.ts
│   │   │   ├── pdf-generator.ts
│   │   │   └── deploy-helpers.ts
│   │   └── constants.ts              # App constants
│   │
│   ├── hooks/                        # Custom React hooks
│   │   ├── useAuth.ts
│   │   ├── usePortfolio.ts
│   │   ├── useFileUpload.ts
│   │   ├── useAutoSave.ts
│   │   └── useTemplates.ts
│   │
│   ├── store/                        # Zustand stores
│   │   ├── authStore.ts
│   │   ├── portfolioStore.ts
│   │   ├── editorStore.ts
│   │   └── uiStore.ts
│   │
│   ├── types/                        # TypeScript types
│   │   ├── portfolio.ts
│   │   ├── template.ts
│   │   ├── user.ts
│   │   └── api.ts
│   │
│   └── config/                       # Configuration
│       ├── env.ts                    # Environment variables
│       └── routes.ts                 # Route definitions
│
├── public/                           # Static assets
│   ├── images/
│   ├── templates/                    # Portfolio templates
│   └── examples/                     # Example portfolios
│
├── tests/                            # Tests
│   ├── unit/
│   ├── integration/
│   └── e2e/
│
├── .storybook/                       # Storybook config
├── .husky/                           # Git hooks
├── tailwind.config.ts                # Tailwind configuration
├── next.config.js                    # Next.js configuration
├── tsconfig.json                     # TypeScript configuration
└── package.json
```

---

## Application Architecture

### Architecture Pattern: **Feature-Sliced Design**

We'll use a hybrid approach combining Next.js App Router conventions with feature-based organization.

### Core Features

1. **Authentication** - Login, signup, session management
2. **Dashboard** - Portfolio listing, management
3. **Portfolio Creation** - Upload, generation, editing, export
4. **Template Gallery** - Browse and select templates
5. **Profile Management** - User settings, preferences

### Component Hierarchy

```
App
├── ThemeProvider
├── AuthProvider
├── QueryProvider
└── Router
    ├── Marketing Pages (SSR)
    │   ├── LandingPage
    │   ├── ExamplesGallery
    │   └── HowItWorks
    │
    ├── Auth Pages (CSR)
    │   ├── Login
    │   └── Signup
    │
    └── Dashboard (CSR, Protected)
        ├── DashboardLayout
        │   ├── Header
        │   ├── Sidebar
        │   └── Content
        │       ├── PortfolioGrid
        │       └── CreateButton
        │
        └── Creation Flow
            ├── TemplateSelection
            ├── FileUpload
            ├── ProcessingScreen
            ├── Preview
            ├── Editor (Split View)
            │   ├── EditorPanel
            │   └── PreviewPanel
            └── Export
```

---

## State Management

### State Architecture

We'll use a **layered state management** approach:

1. **Server State** (React Query) - API data, caching
2. **Global State** (Zustand) - User session, UI state
3. **Local State** (useState) - Component-specific state
4. **Form State** (React Hook Form) - Form inputs, validation

### Zustand Stores

#### Auth Store (`src/store/authStore.ts`)

```typescript
import { create } from 'zustand';
import { persist } from 'zustand/middleware';

interface User {
  id: string;
  email: string;
  name: string;
}

interface AuthState {
  user: User | null;
  token: string | null;
  isAuthenticated: boolean;
  login: (email: string, password: string) => Promise<void>;
  logout: () => void;
  setUser: (user: User) => void;
}

export const useAuthStore = create<AuthState>()(
  persist(
    (set) => ({
      user: null,
      token: null,
      isAuthenticated: false,
      login: async (email, password) => {
        // API call to login
        const response = await fetch('/api/auth/login', {
          method: 'POST',
          body: JSON.stringify({ email, password }),
        });
        const data = await response.json();
        set({ user: data.user, token: data.token, isAuthenticated: true });
      },
      logout: () => {
        set({ user: null, token: null, isAuthenticated: false });
      },
      setUser: (user) => set({ user, isAuthenticated: true }),
    }),
    {
      name: 'auth-storage',
    }
  )
);
```

#### Portfolio Store (`src/store/portfolioStore.ts`)

```typescript
import { create } from 'zustand';

interface Portfolio {
  id: string;
  title: string;
  template: string;
  content: PortfolioContent;
  lastEdited: Date;
  status: 'draft' | 'published';
}

interface PortfolioState {
  currentPortfolio: Portfolio | null;
  portfolios: Portfolio[];
  setCurrentPortfolio: (portfolio: Portfolio) => void;
  updateContent: (content: Partial<PortfolioContent>) => void;
  savePortfolio: () => Promise<void>;
}

export const usePortfolioStore = create<PortfolioState>((set, get) => ({
  currentPortfolio: null,
  portfolios: [],
  setCurrentPortfolio: (portfolio) => set({ currentPortfolio: portfolio }),
  updateContent: (content) => {
    const current = get().currentPortfolio;
    if (current) {
      set({
        currentPortfolio: {
          ...current,
          content: { ...current.content, ...content },
        },
      });
    }
  },
  savePortfolio: async () => {
    const portfolio = get().currentPortfolio;
    if (portfolio) {
      await fetch(`/api/portfolios/${portfolio.id}`, {
        method: 'PUT',
        body: JSON.stringify(portfolio),
      });
    }
  },
}));
```

#### Editor Store (`src/store/editorStore.ts`)

```typescript
import { create } from 'zustand';

interface EditorState {
  activeSection: string;
  isPreviewMode: boolean;
  hasUnsavedChanges: boolean;
  versionHistory: PortfolioContent[];
  setActiveSection: (section: string) => void;
  togglePreview: () => void;
  markUnsaved: () => void;
  markSaved: () => void;
  addToHistory: (content: PortfolioContent) => void;
  undo: () => void;
}

export const useEditorStore = create<EditorState>((set, get) => ({
  activeSection: 'about',
  isPreviewMode: false,
  hasUnsavedChanges: false,
  versionHistory: [],
  setActiveSection: (section) => set({ activeSection: section }),
  togglePreview: () => set((state) => ({ isPreviewMode: !state.isPreviewMode })),
  markUnsaved: () => set({ hasUnsavedChanges: true }),
  markSaved: () => set({ hasUnsavedChanges: false }),
  addToHistory: (content) => {
    const history = get().versionHistory;
    set({ versionHistory: [...history.slice(-19), content] }); // Keep last 20
  },
  undo: () => {
    const history = get().versionHistory;
    if (history.length > 1) {
      // Implement undo logic
    }
  },
}));
```

### React Query Setup

```typescript
// src/lib/api/client.ts
import { QueryClient } from '@tanstack/react-query';

export const queryClient = new QueryClient({
  defaultOptions: {
    queries: {
      staleTime: 1000 * 60 * 5, // 5 minutes
      cacheTime: 1000 * 60 * 10, // 10 minutes
      retry: 1,
      refetchOnWindowFocus: false,
    },
  },
});

// src/hooks/usePortfolio.ts
import { useQuery, useMutation } from '@tanstack/react-query';

export function usePortfolios() {
  return useQuery({
    queryKey: ['portfolios'],
    queryFn: async () => {
      const response = await fetch('/api/portfolios');
      return response.json();
    },
  });
}

export function useCreatePortfolio() {
  return useMutation({
    mutationFn: async (data: CreatePortfolioData) => {
      const response = await fetch('/api/portfolios', {
        method: 'POST',
        body: JSON.stringify(data),
      });
      return response.json();
    },
    onSuccess: () => {
      queryClient.invalidateQueries({ queryKey: ['portfolios'] });
    },
  });
}
```

---

## Routing & Navigation

### Route Structure (Next.js App Router)

```
/ (marketing)                 → Landing page (SSR)
/examples                     → Example gallery (SSR)
/how-it-works                 → How it works (SSR)
/login                        → Login page (CSR)
/signup                       → Signup page (CSR)
/dashboard                    → Dashboard (CSR, Protected)
/create/templates             → Template selection (CSR, Protected)
/create/upload                → File upload (CSR, Protected)
/create/processing            → AI generation (CSR, Protected)
/create/preview/:id           → Portfolio preview (CSR, Protected)
/edit/:id                     → Portfolio editor (CSR, Protected)
/settings                     → User settings (CSR, Protected)
```

### Middleware for Auth Protection

```typescript
// middleware.ts
import { NextResponse } from 'next/server';
import type { NextRequest } from 'next/server';

export function middleware(request: NextRequest) {
  const token = request.cookies.get('auth-token');
  const isAuthPage = request.nextUrl.pathname.startsWith('/login') ||
                     request.nextUrl.pathname.startsWith('/signup');
  const isProtectedPage = request.nextUrl.pathname.startsWith('/dashboard') ||
                          request.nextUrl.pathname.startsWith('/create') ||
                          request.nextUrl.pathname.startsWith('/edit');

  if (isProtectedPage && !token) {
    return NextResponse.redirect(new URL('/login', request.url));
  }

  if (isAuthPage && token) {
    return NextResponse.redirect(new URL('/dashboard', request.url));
  }

  return NextResponse.next();
}

export const config = {
  matcher: ['/dashboard/:path*', '/create/:path*', '/edit/:path*', '/login', '/signup'],
};
```

---

## API Integration

### API Client Setup

```typescript
// src/lib/api/client.ts
import axios from 'axios';

const apiClient = axios.create({
  baseURL: process.env.NEXT_PUBLIC_API_URL || '/api',
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor (add auth token)
apiClient.interceptors.request.use((config) => {
  const token = localStorage.getItem('auth-token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

// Response interceptor (handle errors)
apiClient.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      // Redirect to login
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);

export default apiClient;
```

### API Endpoints

```typescript
// src/lib/api/portfolios.ts
import apiClient from './client';

export const portfolioAPI = {
  getAll: () => apiClient.get('/portfolios'),
  getById: (id: string) => apiClient.get(`/portfolios/${id}`),
  create: (data: CreatePortfolioData) => apiClient.post('/portfolios', data),
  update: (id: string, data: UpdatePortfolioData) =>
    apiClient.put(`/portfolios/${id}`, data),
  delete: (id: string) => apiClient.delete(`/portfolios/${id}`),
  generate: (resumeData: ResumeData) =>
    apiClient.post('/portfolios/generate', resumeData),
};
```

---

## File Upload & Processing

### File Upload Component

```typescript
// src/components/custom/FileUpload.tsx
"use client";

import { useCallback, useState } from 'react';
import { useDropzone } from 'react-dropzone';
import { Upload, File, X } from 'lucide-react';

const ACCEPTED_FORMATS = {
  'application/pdf': ['.pdf'],
  'application/vnd.openxmlformats-officedocument.wordprocessingml.document': ['.docx'],
  'text/plain': ['.txt'],
  'application/json': ['.json'],
};

const MAX_FILE_SIZE = 10 * 1024 * 1024; // 10MB

export function FileUpload({ onUpload }: { onUpload: (file: File) => void }) {
  const [uploadedFile, setUploadedFile] = useState<File | null>(null);
  const [error, setError] = useState<string | null>(null);

  const onDrop = useCallback((acceptedFiles: File[], rejectedFiles: any[]) => {
    setError(null);

    if (rejectedFiles.length > 0) {
      const rejection = rejectedFiles[0];
      if (rejection.file.size > MAX_FILE_SIZE) {
        setError('File size must be less than 10MB');
      } else {
        setError('Invalid file format. Please upload PDF, DOCX, TXT, or JSON');
      }
      return;
    }

    if (acceptedFiles.length > 0) {
      const file = acceptedFiles[0];
      setUploadedFile(file);
      onUpload(file);
    }
  }, [onUpload]);

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: ACCEPTED_FORMATS,
    maxSize: MAX_FILE_SIZE,
    multiple: false,
  });

  return (
    <div className="w-full">
      <div
        {...getRootProps()}
        className={`
          border-2 border-dashed rounded-lg p-12 text-center cursor-pointer
          transition-all duration-200
          ${isDragActive ? 'border-primary bg-primary-light' : 'border-neutral-200'}
          ${error ? 'border-error' : ''}
          hover:border-primary hover:bg-neutral-50
        `}
      >
        <input {...getInputProps()} />
        {!uploadedFile ? (
          <>
            <Upload className="w-12 h-12 mx-auto mb-4 text-neutral-400" />
            <h3 className="text-h4 mb-2">
              {isDragActive ? 'Drop file here' : 'Drag file here or click to browse'}
            </h3>
            <p className="text-body-sm text-neutral-600">
              Supported formats: PDF, DOCX, TXT, JSON
            </p>
            <p className="text-caption text-neutral-500 mt-2">Max file size: 10MB</p>
          </>
        ) : (
          <div className="flex items-center justify-center gap-4">
            <File className="w-8 h-8 text-primary" />
            <div className="text-left">
              <p className="font-medium">{uploadedFile.name}</p>
              <p className="text-body-sm text-neutral-600">
                {(uploadedFile.size / 1024 / 1024).toFixed(2)} MB
              </p>
            </div>
            <button
              onClick={(e) => {
                e.stopPropagation();
                setUploadedFile(null);
              }}
              className="ml-4 p-2 hover:bg-neutral-100 rounded-full"
            >
              <X className="w-5 h-5" />
            </button>
          </div>
        )}
      </div>
      {error && (
        <p className="text-error text-body-sm mt-2">{error}</p>
      )}
    </div>
  );
}
```

### File Parsing

```typescript
// src/lib/parsers/pdf-parser.ts
import * as pdfjsLib from 'pdfjs-dist';

export async function parsePDF(file: File): Promise<string> {
  const arrayBuffer = await file.arrayBuffer();
  const pdf = await pdfjsLib.getDocument({ data: arrayBuffer }).promise;

  let text = '';
  for (let i = 1; i <= pdf.numPages; i++) {
    const page = await pdf.getPage(i);
    const content = await page.getTextContent();
    const pageText = content.items.map((item: any) => item.str).join(' ');
    text += pageText + '\n';
  }

  return text;
}

// src/lib/parsers/docx-parser.ts
import mammoth from 'mammoth';

export async function parseDOCX(file: File): Promise<string> {
  const arrayBuffer = await file.arrayBuffer();
  const result = await mammoth.extractRawText({ arrayBuffer });
  return result.value;
}
```

---

## Real-Time Preview System

### Preview Component with Live Updates

```typescript
// src/components/custom/PortfolioPreview.tsx
"use client";

import { useEffect, useRef } from 'react';
import { usePortfolioStore } from '@/store/portfolioStore';

export function PortfolioPreview() {
  const { currentPortfolio } = usePortfolioStore();
  const iframeRef = useRef<HTMLIFrameElement>(null);

  useEffect(() => {
    if (iframeRef.current && currentPortfolio) {
      // Generate HTML from portfolio content
      const html = generatePortfolioHTML(currentPortfolio);

      // Inject into iframe
      const iframeDoc = iframeRef.current.contentDocument;
      if (iframeDoc) {
        iframeDoc.open();
        iframeDoc.write(html);
        iframeDoc.close();
      }
    }
  }, [currentPortfolio]);

  return (
    <div className="w-full h-full bg-white rounded-lg shadow-lg overflow-hidden">
      <iframe
        ref={iframeRef}
        className="w-full h-full border-0"
        title="Portfolio Preview"
        sandbox="allow-same-origin allow-scripts"
      />
    </div>
  );
}

function generatePortfolioHTML(portfolio: Portfolio): string {
  // Generate complete HTML with inline CSS
  return `
    <!DOCTYPE html>
    <html lang="en">
    <head>
      <meta charset="UTF-8">
      <meta name="viewport" content="width=device-width, initial-scale=1.0">
      <title>${portfolio.title}</title>
      <style>
        /* Inline CSS from template */
        ${getTemplateStyles(portfolio.template)}
      </style>
    </head>
    <body>
      ${renderPortfolioContent(portfolio.content)}
    </body>
    </html>
  `;
}
```

---

## Authentication & Authorization

### NextAuth.js Setup

```typescript
// src/app/api/auth/[...nextauth]/route.ts
import NextAuth from 'next-auth';
import CredentialsProvider from 'next-auth/providers/credentials';
import GoogleProvider from 'next-auth/providers/google';

const handler = NextAuth({
  providers: [
    CredentialsProvider({
      name: 'Credentials',
      credentials: {
        email: { label: "Email", type: "email" },
        password: { label: "Password", type: "password" }
      },
      async authorize(credentials) {
        // Validate credentials with backend
        const response = await fetch(`${process.env.API_URL}/auth/login`, {
          method: 'POST',
          body: JSON.stringify(credentials),
        });

        const user = await response.json();
        if (response.ok && user) {
          return user;
        }
        return null;
      }
    }),
    GoogleProvider({
      clientId: process.env.GOOGLE_CLIENT_ID!,
      clientSecret: process.env.GOOGLE_CLIENT_SECRET!,
    }),
  ],
  pages: {
    signIn: '/login',
    signOut: '/login',
    error: '/login',
  },
  callbacks: {
    async jwt({ token, user }) {
      if (user) {
        token.id = user.id;
      }
      return token;
    },
    async session({ session, token }) {
      if (session.user) {
        session.user.id = token.id as string;
      }
      return session;
    },
  },
});

export { handler as GET, handler as POST };
```

---

## Data Persistence

### Auto-Save Implementation

```typescript
// src/hooks/useAutoSave.ts
import { useEffect, useRef } from 'react';
import { usePortfolioStore } from '@/store/portfolioStore';
import { useEditorStore } from '@/store/editorStore';
import { debounce } from 'lodash';

export function useAutoSave() {
  const { currentPortfolio, savePortfolio } = usePortfolioStore();
  const { markSaved, markUnsaved } = useEditorStore();

  const debouncedSave = useRef(
    debounce(async () => {
      await savePortfolio();
      markSaved();
    }, 2000) // Auto-save after 2 seconds of inactivity
  ).current;

  useEffect(() => {
    if (currentPortfolio) {
      markUnsaved();
      debouncedSave();
    }
  }, [currentPortfolio]);

  return { save: savePortfolio };
}
```

---

## Export & Deployment

### HTML Export

```typescript
// src/lib/generators/html-generator.ts
export function generateSingleFileHTML(portfolio: Portfolio): string {
  const template = getTemplate(portfolio.template);

  return `
    <!DOCTYPE html>
    <html lang="en">
    <head>
      <meta charset="UTF-8">
      <meta name="viewport" content="width=device-width, initial-scale=1.0">
      <meta name="description" content="${portfolio.content.about.substring(0, 160)}">
      <title>${portfolio.title}</title>
      <style>
        ${template.css}
      </style>
    </head>
    <body>
      ${renderContent(portfolio.content, template)}
      <script>
        ${template.js || ''}
      </script>
    </body>
    </html>
  `;
}
```

### PDF Export

```typescript
// src/lib/generators/pdf-generator.ts
import html2canvas from 'html2canvas';
import jsPDF from 'jspdf';

export async function generatePDF(portfolioElement: HTMLElement): Promise<Blob> {
  const canvas = await html2canvas(portfolioElement, {
    scale: 2,
    useCORS: true,
  });

  const imgData = canvas.toDataURL('image/png');
  const pdf = new jsPDF('p', 'mm', 'a4');
  const pdfWidth = pdf.internal.pageSize.getWidth();
  const pdfHeight = (canvas.height * pdfWidth) / canvas.width;

  pdf.addImage(imgData, 'PNG', 0, 0, pdfWidth, pdfHeight);
  return pdf.output('blob');
}
```

### Deployment to Hosting

```typescript
// src/lib/generators/deploy-helpers.ts
import { Octokit } from '@octokit/rest';

export async function deployToGitHubPages(
  html: string,
  token: string,
  repo: string
): Promise<string> {
  const octokit = new Octokit({ auth: token });

  // Create/update index.html in gh-pages branch
  await octokit.repos.createOrUpdateFileContents({
    owner: 'user',
    repo,
    path: 'index.html',
    message: 'Deploy portfolio',
    content: Buffer.from(html).toString('base64'),
    branch: 'gh-pages',
  });

  return `https://username.github.io/${repo}`;
}

export async function deployToNetlify(
  html: string,
  apiToken: string
): Promise<string> {
  // Use Netlify API to deploy
  const response = await fetch('https://api.netlify.com/api/v1/sites', {
    method: 'POST',
    headers: {
      'Authorization': `Bearer ${apiToken}`,
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      files: {
        'index.html': html,
      },
    }),
  });

  const data = await response.json();
  return data.url;
}
```

---

## Performance Optimization

### Code Splitting & Lazy Loading

```typescript
// Lazy load heavy components
const RichTextEditor = dynamic(() => import('@/components/custom/RichTextEditor'), {
  loading: () => <Skeleton className="w-full h-96" />,
  ssr: false,
});

const PDFGenerator = dynamic(() => import('@/lib/generators/pdf-generator'), {
  ssr: false,
});
```

### Image Optimization

```typescript
import Image from 'next/image';

<Image
  src="/templates/modern-tech.jpg"
  alt="Modern Tech Template"
  width={600}
  height={400}
  loading="lazy"
  placeholder="blur"
/>
```

### Virtual Scrolling for Lists

```typescript
import { useVirtualizer } from '@tanstack/react-virtual';

export function PortfolioGrid({ portfolios }: { portfolios: Portfolio[] }) {
  const parentRef = useRef<HTMLDivElement>(null);

  const virtualizer = useVirtualizer({
    count: portfolios.length,
    getScrollElement: () => parentRef.current,
    estimateSize: () => 300,
  });

  return (
    <div ref={parentRef} className="h-screen overflow-auto">
      <div style={{ height: `${virtualizer.getTotalSize()}px` }}>
        {virtualizer.getVirtualItems().map((virtualRow) => (
          <div
            key={virtualRow.key}
            style={{
              position: 'absolute',
              top: 0,
              left: 0,
              width: '100%',
              height: `${virtualRow.size}px`,
              transform: `translateY(${virtualRow.start}px)`,
            }}
          >
            <PortfolioCard portfolio={portfolios[virtualRow.index]} />
          </div>
        ))}
      </div>
    </div>
  );
}
```

---

## Security Considerations

### Input Sanitization

```typescript
import DOMPurify from 'isomorphic-dompurify';

export function sanitizeHTML(html: string): string {
  return DOMPurify.sanitize(html, {
    ALLOWED_TAGS: ['p', 'h1', 'h2', 'h3', 'ul', 'ol', 'li', 'a', 'strong', 'em'],
    ALLOWED_ATTR: ['href', 'target', 'rel'],
  });
}
```

### Environment Variables

```typescript
// src/config/env.ts
export const env = {
  apiUrl: process.env.NEXT_PUBLIC_API_URL!,
  claudeApiKey: process.env.CLAUDE_API_KEY!,
  nextAuthSecret: process.env.NEXTAUTH_SECRET!,
  googleClientId: process.env.GOOGLE_CLIENT_ID!,
} as const;

// Validate at build time
Object.entries(env).forEach(([key, value]) => {
  if (!value) {
    throw new Error(`Missing environment variable: ${key}`);
  }
});
```

---

## Testing Strategy

### Unit Testing (Vitest)

```typescript
// src/lib/utils/validators.test.ts
import { describe, it, expect } from 'vitest';
import { validateEmail, validateFileSize } from './validators';

describe('validators', () => {
  it('validates email correctly', () => {
    expect(validateEmail('test@example.com')).toBe(true);
    expect(validateEmail('invalid-email')).toBe(false);
  });

  it('validates file size', () => {
    expect(validateFileSize(5 * 1024 * 1024)).toBe(true); // 5MB
    expect(validateFileSize(15 * 1024 * 1024)).toBe(false); // 15MB
  });
});
```

### Component Testing (React Testing Library)

```typescript
// src/components/custom/FileUpload.test.tsx
import { render, screen, fireEvent } from '@testing-library/react';
import { FileUpload } from './FileUpload';

describe('FileUpload', () => {
  it('renders upload zone', () => {
    render(<FileUpload onUpload={jest.fn()} />);
    expect(screen.getByText(/drag file here/i)).toBeInTheDocument();
  });

  it('shows error for invalid file', async () => {
    const onUpload = jest.fn();
    render(<FileUpload onUpload={onUpload} />);

    const file = new File(['content'], 'test.exe', { type: 'application/exe' });
    const input = screen.getByRole('textbox', { hidden: true });

    fireEvent.change(input, { target: { files: [file] } });

    expect(await screen.findByText(/invalid file format/i)).toBeInTheDocument();
  });
});
```

### E2E Testing (Playwright)

```typescript
// tests/e2e/portfolio-creation.spec.ts
import { test, expect } from '@playwright/test';

test('complete portfolio creation flow', async ({ page }) => {
  // Login
  await page.goto('/login');
  await page.fill('[name="email"]', 'test@example.com');
  await page.fill('[name="password"]', 'password123');
  await page.click('button[type="submit"]');

  // Navigate to create
  await expect(page).toHaveURL('/dashboard');
  await page.click('text=Create New Portfolio');

  // Select template
  await page.click('text=Modern Tech');
  await page.click('text=Continue');

  // Upload file
  const fileInput = await page.locator('input[type="file"]');
  await fileInput.setInputFiles('tests/fixtures/sample-resume.pdf');

  // Wait for generation
  await expect(page.locator('text=Generating portfolio')).toBeVisible();
  await expect(page.locator('text=Preview')).toBeVisible({ timeout: 15000 });

  // Verify content
  await expect(page.locator('h1')).toContainText('John Doe');
});
```

---

## Deployment & CI/CD

### Vercel Deployment

```bash
# Install Vercel CLI
npm install -g vercel

# Deploy
vercel --prod
```

### GitHub Actions CI/CD

```yaml
# .github/workflows/deploy.yml
name: Deploy to Vercel

on:
  push:
    branches: [main]
  pull_request:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - uses: actions/setup-node@v3
        with:
          node-version: '18'
      - run: npm ci
      - run: npm run lint
      - run: npm run test
      - run: npm run build

  deploy:
    needs: test
    runs-on: ubuntu-latest
    if: github.ref == 'refs/heads/main'
    steps:
      - uses: actions/checkout@v3
      - uses: amondnet/vercel-action@v25
        with:
          vercel-token: ${{ secrets.VERCEL_TOKEN }}
          vercel-org-id: ${{ secrets.VERCEL_ORG_ID }}
          vercel-project-id: ${{ secrets.VERCEL_PROJECT_ID }}
          vercel-args: '--prod'
```

---

## Summary

This front-end architecture provides:

✅ **Modern Stack** - Next.js 14, React 18, TypeScript, Tailwind CSS
✅ **Scalable Structure** - Feature-based organization
✅ **State Management** - Zustand + React Query
✅ **Real-Time Preview** - Live portfolio updates
✅ **File Processing** - PDF, DOCX, TXT, JSON parsing
✅ **Export Options** - HTML, PDF, deployment
✅ **Authentication** - NextAuth.js with multiple providers
✅ **Performance** - Code splitting, lazy loading, virtual scrolling
✅ **Testing** - Unit, component, and E2E tests
✅ **CI/CD** - GitHub Actions + Vercel deployment

**Next Steps:**
1. Set up project structure
2. Implement design system (see [Design System Setup Guide](./design-system-setup-guide.md))
3. Build core components
4. Integrate with backend APIs
5. Implement testing strategy
6. Deploy to production

---

**Questions?** Refer to [Front-End Specification](./front-end-spec.md) for detailed UX requirements.
