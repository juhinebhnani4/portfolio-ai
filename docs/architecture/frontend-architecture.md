# Frontend Architecture

## Component Organization

```
frontend/src/
├── app/                     # Next.js 14 App Router
├── components/
│   ├── ui/                  # shadcn/ui primitives
│   ├── shared/              # Shared components
│   ├── portfolio/           # Portfolio-specific
│   ├── interview/           # Interview-specific
│   └── optimizer/           # Optimizer-specific
├── lib/
│   ├── api/                 # API client services
│   ├── hooks/               # Custom React hooks
│   └── utils/               # Utility functions
├── stores/                  # Zustand state stores
└── types/                   # TypeScript definitions
```

## State Management

- **React Context:** Authentication state
- **Zustand:** Interview session state (with LocalStorage persistence)
- **Server Components:** Initial data fetching (RSC pattern)
- **URL State:** Shareable state (filters, pagination)

## API Client

Axios-based HTTP client with:
- Automatic auth token injection
- Retry logic for 429 rate limits
- 30s timeout
- Error response interceptors

---
