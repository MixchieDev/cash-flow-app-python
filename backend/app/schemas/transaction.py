"""
Transaction schemas for cash flow recording
"""
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime, date
from decimal import Decimal

from app.models.transaction import TransactionType, TransactionSource
from app.schemas.customer import CustomerResponse
from app.schemas.company import ExpenseCategoryResponse


class TransactionBase(BaseModel):
    """Base transaction schema"""
    description: str = Field(..., min_length=1, max_length=500)
    amount: Decimal = Field(..., gt=0)
    type: TransactionType
    date: datetime
    customer_id: Optional[int] = None
    expense_id: Optional[int] = None
    notes: Optional[str] = None
    reference_number: Optional[str] = Field(None, max_length=100)
    tags: Optional[str] = None


class TransactionCreate(TransactionBase):
    """Transaction creation schema"""
    source: TransactionSource = TransactionSource.MANUAL


class TransactionUpdate(BaseModel):
    """Transaction update schema"""
    description: Optional[str] = Field(None, min_length=1, max_length=500)
    amount: Optional[Decimal] = Field(None, gt=0)
    type: Optional[TransactionType] = None
    date: Optional[datetime] = None
    notes: Optional[str] = None
    reference_number: Optional[str] = Field(None, max_length=100)
    tags: Optional[str] = None


class TransactionResponse(TransactionBase):
    """Transaction response schema"""
    id: int
    source: TransactionSource
    scheduled_payment_id: Optional[int] = None
    is_recurring: bool
    is_reconciled: bool
    company_id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    # Computed field
    signed_amount: Decimal
    
    class Config:
        from_attributes = True


class TransactionDetailResponse(TransactionResponse):
    """Detailed transaction with relationships"""
    customer: Optional[CustomerResponse] = None


class CashFlowSummary(BaseModel):
    """Cash flow summary for dashboard"""
    opening_balance: Decimal
    total_inflow: Decimal
    total_outflow: Decimal
    closing_balance: Decimal
    net_flow: Decimal
    transaction_count: int


class DailyCashFlow(BaseModel):
    """Daily cash flow data"""
    date: date
    inflow: Decimal
    outflow: Decimal
    net: Decimal
    balance: Decimal
    transaction_count: int


class CashFlowProjection(BaseModel):
    """Cash flow projection data"""
    date: date
    balance: Decimal
    inflow: Decimal
    outflow: Decimal
    net: Decimal
    is_projected: bool = True


class ProjectionRequest(BaseModel):
    """Cash flow projection request"""
    period_days: int = Field(default=30, ge=1, le=1095)
    mode: str = Field(default="scheduled", regex="^(scheduled|conservative|optimistic)$")