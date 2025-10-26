# Backend Architecture

## Service Organization

```
backend/
├── api/                     # API routes (controllers)
├── services/                # Business logic
├── models/                  # Pydantic schemas
├── db/                      # Database layer
├── middleware/              # Custom middleware
├── utils/                   # Utilities
├── templates/               # Jinja2 HTML templates
└── tests/                   # Backend tests
```

## Key Patterns

- Layered architecture (routes → services → database)
- Dependency injection for testability
- Service layer encapsulation
- Async/await for non-blocking I/O

---
