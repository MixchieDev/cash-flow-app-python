"""
Company schemas for organization management
"""
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime
from decimal import Decimal

from app.schemas.user import UserResponse


class CompanyBase(BaseModel):
    """Base company schema"""
    name: str = Field(..., min_length=1, max_length=255)
    description: Optional[str] = None
    starting_balance: Decimal = Field(default=0, ge=0)
    low_cash_threshold: Decimal = Field(default=50000, ge=0)
    vat_enabled: bool = True
    vat_rate: Decimal = Field(default=Decimal("0.12"), ge=0, le=1)
    currency_code: str = Field(default="PHP", max_length=3)
    currency_symbol: str = Field(default="₱", max_length=5)
    address: Optional[str] = None
    phone: Optional[str] = Field(None, max_length=20)
    email: Optional[str] = None
    website: Optional[str] = None
    tax_id: Optional[str] = Field(None, max_length=50)


class CompanyCreate(CompanyBase):
    """Company creation schema"""
    pass


class CompanyUpdate(BaseModel):
    """Company update schema"""
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = None
    starting_balance: Optional[Decimal] = Field(None, ge=0)
    low_cash_threshold: Optional[Decimal] = Field(None, ge=0)
    vat_enabled: Optional[bool] = None
    vat_rate: Optional[Decimal] = Field(None, ge=0, le=1)
    currency_code: Optional[str] = Field(None, max_length=3)
    currency_symbol: Optional[str] = Field(None, max_length=5)
    address: Optional[str] = None
    phone: Optional[str] = Field(None, max_length=20)
    email: Optional[str] = None
    website: Optional[str] = None
    tax_id: Optional[str] = Field(None, max_length=50)


class CompanyResponse(CompanyBase):
    """Company response schema"""
    id: int
    owner_id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    is_active: bool
    
    class Config:
        from_attributes = True


class CompanyDetailResponse(CompanyResponse):
    """Detailed company response with relationships"""
    owner: UserResponse
    user_count: int = 0
    customer_count: int = 0
    expense_count: int = 0
    current_balance: Decimal = 0


class ExpenseCategoryBase(BaseModel):
    """Base expense category schema"""
    name: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = None
    color: Optional[str] = Field(None, regex=r'^#[0-9A-Fa-f]{6}$')


class ExpenseCategoryCreate(ExpenseCategoryBase):
    """Expense category creation schema"""
    pass


class ExpenseCategoryUpdate(BaseModel):
    """Expense category update schema"""
    name: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = None
    color: Optional[str] = Field(None, regex=r'^#[0-9A-Fa-f]{6}$')


class ExpenseCategoryResponse(ExpenseCategoryBase):
    """Expense category response schema"""
    id: int
    company_id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True


class CompanyMemberResponse(BaseModel):
    """Company member response schema"""
    user: UserResponse
    role: str
    joined_at: datetime