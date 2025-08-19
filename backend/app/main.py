"""
FastAPI Cash Flow Management System
Main application entry point
"""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from app.core.config import settings
from app.core.database import create_tables
from app.api import auth, companies, customers, expenses, transactions, projections


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Handle application startup and shutdown"""
    # Startup
    await create_tables()
    yield
    # Shutdown
    pass


# Create FastAPI application
app = FastAPI(
    title="Cash Flow Management API",
    description="A comprehensive API for managing business cash flow, customers, and financial projections",
    version="2.0.0",
    lifespan=lifespan,
    docs_url="/docs",
    redoc_url="/redoc"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])
app.include_router(companies.router, prefix="/api/companies", tags=["Companies"])
app.include_router(customers.router, prefix="/api/customers", tags=["Customers"])
app.include_router(expenses.router, prefix="/api/expenses", tags=["Expenses"])
app.include_router(transactions.router, prefix="/api/transactions", tags=["Transactions"])
app.include_router(projections.router, prefix="/api/projections", tags=["Projections"])


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Cash Flow Management API",
        "version": "2.0.0",
        "docs": "/docs"
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )