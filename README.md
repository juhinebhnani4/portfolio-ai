# Portfolio AI

AI-powered portfolio generation, interview simulation, and resume optimization platform.

## Prerequisites

- **Python**: 3.10 or higher
- **Node.js**: 18 or higher
- **npm**: Latest version

## Project Structure

```
portfolio_ai/
├── backend/          # FastAPI backend
│   ├── main.py
│   ├── requirements.txt
│   └── venv/
├── frontend/         # Next.js frontend
│   ├── app/
│   ├── components/
│   ├── lib/
│   └── package.json
├── .env.example
└── README.md
```

## Setup Instructions

### 1. Clone the Repository

```bash
git clone <repository-url>
cd portfolio_ai
```

### 2. Environment Variables

Copy `.env.example` to `.env` and fill in your API keys:

```bash
cp .env.example .env
```

Required environment variables:
- `CLAUDE_API_KEY` - Your Anthropic Claude API key
- `SUPABASE_URL` - Your Supabase project URL
- `SUPABASE_ANON_KEY` - Your Supabase anonymous key (for frontend)
- `SUPABASE_SERVICE_KEY` - Your Supabase service role key (for backend)

### 3. Backend Setup

```bash
# Navigate to backend directory
cd backend

# Activate virtual environment
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install dependencies (if not already installed)
pip install -r requirements.txt

# Run the backend server
uvicorn main:app --reload
```

The backend API will be available at: **http://localhost:8000**

API Documentation: **http://localhost:8000/docs**

### 4. Frontend Setup

Open a new terminal window:

```bash
# Navigate to frontend directory
cd frontend

# Install dependencies (if not already installed)
npm install

# Run the development server
npm run dev
```

The frontend will be available at: **http://localhost:3000**

## Development Workflow

1. Start the backend server in one terminal
2. Start the frontend dev server in another terminal
3. Access the application at http://localhost:3000
4. API endpoints are available at http://localhost:8000

## Available Scripts

### Backend
- `uvicorn main:app --reload` - Start development server with hot reload
- `pytest` - Run tests (when implemented)

### Frontend
- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run start` - Start production server
- `npm run lint` - Run ESLint

## Tech Stack

- **Backend**: FastAPI, Python 3.10+, Uvicorn
- **Frontend**: Next.js 14+, React 18, TypeScript 5.3+, Tailwind CSS
- **Database**: Supabase (PostgreSQL)
- **AI**: Anthropic Claude API
- **File Processing**: PyPDF2, python-docx

## License

MIT
