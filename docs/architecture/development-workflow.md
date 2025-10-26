# Development Workflow

## Local Setup

**Prerequisites:** Node.js 18+, Python 3.10+, Git

**Setup Commands:**
```bash
# Clone and install
git clone <repo-url>
cd portfolio_ai
cd frontend && npm install
cd ../backend && python -m venv venv && pip install -r requirements.txt

# Configure environment
cp frontend/.env.local.example frontend/.env.local
cp backend/.env.example backend/.env
# Edit both .env files with API keys

# Run development servers
npm run dev:all  # From root (runs both frontend and backend)
```

## Development Commands

```bash
npm run dev           # Frontend only
npm run dev:backend   # Backend only
npm run dev:all       # Both concurrently
npm test              # Run all tests
npm run lint          # Lint frontend
npm run format        # Format code
```

---
