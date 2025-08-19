# Cash Flow Management System - Python Version

A modern full-stack cash flow management application built with FastAPI and React.

## Architecture

### Backend (FastAPI)
- **Framework**: FastAPI with Pydantic validation
- **Database**: PostgreSQL with SQLAlchemy ORM
- **Authentication**: JWT tokens with OAuth2
- **Features**: REST API, auto-generated docs, type safety

### Frontend (React + TypeScript)
- **Framework**: React 18 with TypeScript
- **Build Tool**: Vite for fast development
- **State Management**: Zustand for global state
- **UI Components**: Tailwind CSS + Headless UI
- **Charts**: Chart.js with react-chartjs-2

## Project Structure

```
cash-flow-app-python/
├── backend/                 # FastAPI backend
│   ├── app/
│   │   ├── api/            # API routes
│   │   ├── core/           # Core configurations
│   │   ├── models/         # SQLAlchemy models
│   │   ├── schemas/        # Pydantic schemas
│   │   ├── services/       # Business logic
│   │   └── main.py         # FastAPI app entry
│   ├── alembic/            # Database migrations
│   ├── requirements.txt    # Python dependencies
│   └── .env               # Environment variables
├── frontend/               # React frontend
│   ├── src/
│   │   ├── components/     # React components
│   │   ├── pages/          # Page components
│   │   ├── stores/         # Zustand stores
│   │   ├── services/       # API services
│   │   └── types/          # TypeScript types
│   ├── public/             # Static assets
│   └── package.json        # Node dependencies
└── docker-compose.yml      # Development environment
```

## Features Converted from Original

✅ Multi-company management
✅ Customer payment scheduling
✅ Expense tracking with categories
✅ Transaction recording
✅ Cash flow projections
✅ VAT calculations
✅ Import/Export functionality
✅ Advanced filtering and search
✅ Interactive charts and dashboards

## Development Setup

### Prerequisites
- Python 3.11+
- Node.js 18+
- PostgreSQL 15+
- Docker (optional)

### Quick Start

1. **Backend Setup**
```bash
cd backend
python -m venv venv
source venv/bin/activate  # or venv\Scripts\activate on Windows
pip install -r requirements.txt
alembic upgrade head
uvicorn app.main:app --reload
```

2. **Frontend Setup**
```bash
cd frontend
npm install
npm run dev
```

3. **Using Docker**
```bash
docker-compose up -d
```

## API Documentation

FastAPI provides automatic API documentation:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Deployment

The application can be deployed using:
- **Backend**: Docker + PostgreSQL on any cloud provider
- **Frontend**: Static hosting (Vercel, Netlify) or Docker
- **Database**: Managed PostgreSQL (AWS RDS, Google Cloud SQL)