# Error Handling Strategy

## Standardized Error Format

```typescript
interface ApiError {
  error: {
    code: string;          // Machine-readable
    message: string;       // User-friendly
    details?: object;      // Additional context
    timestamp: string;     // ISO 8601
    request_id: string;    // For debugging
  };
}
```

## Error Flow

1. External service fails
2. Backend logs error with context
3. Backend retries if retryable (exponential backoff)
4. Backend returns structured ErrorResponse
5. Frontend maps error code to user message
6. Frontend displays user-friendly error with retry option

---
