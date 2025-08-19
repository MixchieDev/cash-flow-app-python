"""
Customer management API endpoints
"""
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List, Optional

from app.core.database import get_db
from app.core.security import get_current_active_user
from app.schemas.customer import CustomerCreate, CustomerUpdate, CustomerResponse, CustomerSummary
from app.services.customer_service import CustomerService
from app.models.user import User

router = APIRouter()

# TODO: Implement customer endpoints
# - GET /companies/{company_id}/customers - list customers
# - POST /companies/{company_id}/customers - create customer
# - GET /companies/{company_id}/customers/{customer_id} - get customer
# - PATCH /companies/{company_id}/customers/{customer_id} - update customer
# - DELETE /companies/{company_id}/customers/{customer_id} - delete customer
# - GET /companies/{company_id}/customers/summary - customer summary
# - POST /companies/{company_id}/customers/{customer_id}/record-payment - record payment