# Deployment Architecture

## Deployment Strategy

**Frontend:**
- Platform: Vercel
- Trigger: Git push to main
- Build: `npm run build`
- Output: `.next` directory
- CDN: Vercel Edge Network (global)

**Backend:**
- Platform: Railway
- Trigger: Git push to main
- Build: `pip install -r requirements.txt`
- Start: `uvicorn main:app --host 0.0.0.0 --port $PORT`

## Environments

| Environment | Frontend URL | Backend URL | Purpose |
|-------------|-------------|-------------|---------|
| Development | localhost:3000 | localhost:8000 | Local dev |
| Staging | staging.yourplatform.vercel.app | staging-api.railway.app | Pre-prod |
| Production | yourplatform.com | api.yourplatform.com | Live |

## CI/CD Pipeline

GitHub Actions workflows for:
- Automated testing on pull requests
- Automated deployment to Vercel (frontend)
- Automated deployment to Railway (backend)
- Separate workflows for path-based triggers

---
