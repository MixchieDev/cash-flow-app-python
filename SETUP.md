# Development Setup Guide

This guide will help you set up the Cash Flow Management System for development.

## Prerequisites

- Python 3.11+
- Node.js 18+
- PostgreSQL 15+
- Docker and Docker Compose (optional)

## Quick Start with Docker

1. **Clone and navigate to the project:**
```bash
cd /Users/yahshua/cash-flow-app-python
```

2. **Start all services:**
```bash
docker-compose up -d
```

3. **Access the application:**
   - Frontend: http://localhost:3000
   - Backend API: http://localhost:8000
   - API Documentation: http://localhost:8000/docs

## Manual Setup (Without Docker)

### Backend Setup

1. **Navigate to backend directory:**
```bash
cd backend
```

2. **Create and activate virtual environment:**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Set up environment variables:**
```bash
cp .env.example .env
# Edit .env with your database credentials
```

5. **Set up PostgreSQL database:**
```sql
-- Connect to PostgreSQL and create database
CREATE DATABASE cashflow_db;
CREATE USER cashflow_user WITH PASSWORD 'your_password';
GRANT ALL PRIVILEGES ON DATABASE cashflow_db TO cashflow_user;
```

6. **Run database migrations:**
```bash
alembic upgrade head
```

7. **Start the backend server:**
```bash
uvicorn app.main:app --reload
```

### Frontend Setup

1. **Navigate to frontend directory:**
```bash
cd frontend
```

2. **Install dependencies:**
```bash
npm install
```

3. **Set up environment variables:**
```bash
cp .env.example .env.local
# Edit .env.local if needed
```

4. **Start the development server:**
```bash
npm run dev
```

## Database Migrations

To create a new migration after model changes:

```bash
cd backend
alembic revision --autogenerate -m "Description of changes"
alembic upgrade head
```

## Project Structure Overview

```
cash-flow-app-python/
├── backend/                 # FastAPI backend
│   ├── app/
│   │   ├── api/            # API route handlers
│   │   ├── core/           # Core configurations
│   │   ├── models/         # SQLAlchemy models
│   │   ├── schemas/        # Pydantic schemas
│   │   ├── services/       # Business logic
│   │   └── main.py         # FastAPI app
│   ├── alembic/            # Database migrations
│   └── requirements.txt    # Python dependencies
├── frontend/               # React frontend
│   ├── src/
│   │   ├── components/     # Reusable components
│   │   ├── pages/          # Page components
│   │   ├── stores/         # Zustand state stores
│   │   ├── services/       # API service functions
│   │   └── types/          # TypeScript type definitions
│   └── package.json        # Node dependencies
└── docker-compose.yml      # Development environment
```

## API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - User login
- `GET /api/auth/me` - Get current user
- `PATCH /api/auth/me` - Update user profile

### Companies
- `GET /api/companies` - List user companies
- `POST /api/companies` - Create company
- `GET /api/companies/{id}` - Get company details
- `PATCH /api/companies/{id}` - Update company

### Customers
- `GET /api/companies/{id}/customers` - List customers
- `POST /api/companies/{id}/customers` - Create customer
- `PATCH /api/companies/{id}/customers/{id}` - Update customer

### Additional endpoints for transactions, expenses, and projections...

## Key Features Implemented

✅ **Backend Architecture**
- FastAPI with automatic API documentation
- SQLAlchemy ORM with async support
- JWT authentication with OAuth2
- Multi-tenant company structure
- Pydantic validation and serialization

✅ **Frontend Architecture**
- React 18 with TypeScript
- Vite for fast development
- Zustand for state management
- Tailwind CSS for styling
- React Router for navigation

✅ **Development Environment**
- Docker Compose for easy setup
- Hot reloading for both backend and frontend
- PostgreSQL database with proper schema
- Environment-based configuration

## Next Steps for Full Implementation

1. **Complete API Endpoints**: Implement remaining customer, expense, and transaction endpoints
2. **Business Logic**: Add cash flow calculation and projection algorithms
3. **Frontend Features**: Build interactive components for data entry and visualization
4. **Charts Integration**: Implement Chart.js for financial visualizations
5. **Testing**: Add unit and integration tests
6. **Authentication**: Complete user management and company access controls
7. **Import/Export**: Add CSV/JSON data import/export functionality

## Testing

Run backend tests:
```bash
cd backend
pytest
```

Run frontend tests:
```bash
cd frontend
npm test
```

## Production Deployment

For production deployment, see the deployment guides for:
- Backend: Docker + PostgreSQL on cloud providers
- Frontend: Static hosting (Vercel, Netlify) or containerized deployment
- Database: Managed PostgreSQL services

The application is designed to be cloud-native and can be deployed on any modern cloud infrastructure.