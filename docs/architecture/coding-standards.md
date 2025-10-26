# Coding Standards

## Critical Fullstack Rules

- **Type Sharing:** Define shared types in common location
- **API Calls:** Always use service layer (never direct HTTP calls)
- **Environment Variables:** Access through config objects only
- **Error Handling:** All API routes use standard ErrorResponse schema
- **State Updates:** Never mutate state directly
- **File Uploads:** Validate with magic bytes, not extensions
- **Async/Await:** Always use for I/O operations

## Naming Conventions

| Element | Frontend | Backend | Example |
|---------|----------|---------|---------|
| Components | PascalCase | - | `UserProfile.tsx` |
| Hooks | camelCase + 'use' | - | `useAuth.ts` |
| API Routes | - | kebab-case | `/api/user-profile` |
| Database Tables | - | snake_case | `resume_metadata` |
| Functions | camelCase | snake_case | `getData()` / `get_data()` |

---
