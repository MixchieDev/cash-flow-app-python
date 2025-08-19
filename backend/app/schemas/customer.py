"""
Customer schemas for payment management
"""
from pydantic import BaseModel, Field, EmailStr
from typing import Optional
from datetime import datetime, date
from decimal import Decimal

from app.models.customer import PaymentFrequency, CustomerStatus, PaymentStatus


class CustomerBase(BaseModel):
    """Base customer schema"""
    name: str = Field(..., min_length=1, max_length=255)
    email: Optional[EmailStr] = None
    phone: Optional[str] = Field(None, max_length=20)
    address: Optional[str] = None
    amount: Decimal = Field(..., gt=0)
    frequency: PaymentFrequency
    payment_date: Optional[int] = Field(None, ge=1, le=31)
    one_time_payment_date: Optional[date] = None
    vat_applicable: bool = True
    remarks: Optional[str] = None
    category: Optional[str] = Field(None, max_length=50)


class CustomerCreate(CustomerBase):
    """Customer creation schema"""
    pass


class CustomerUpdate(BaseModel):
    """Customer update schema"""
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    email: Optional[EmailStr] = None
    phone: Optional[str] = Field(None, max_length=20)
    address: Optional[str] = None
    amount: Optional[Decimal] = Field(None, gt=0)
    frequency: Optional[PaymentFrequency] = None
    payment_date: Optional[int] = Field(None, ge=1, le=31)
    one_time_payment_date: Optional[date] = None
    vat_applicable: Optional[bool] = None
    status: Optional[CustomerStatus] = None
    last_paid: Optional[date] = None
    remarks: Optional[str] = None
    category: Optional[str] = Field(None, max_length=50)


class CustomerResponse(CustomerBase):
    """Customer response schema"""
    id: int
    status: CustomerStatus
    last_paid: Optional[date] = None
    company_id: int
    created_at: datetime
    updated_at: Optional[datetime] = None
    
    # Computed fields
    total_amount: Decimal
    vat_amount: Decimal
    
    class Config:
        from_attributes = True


class CustomerSummary(BaseModel):
    """Customer summary for dashboard"""
    total_customers: int
    active_customers: int
    total_arrears: Decimal
    overdue_accounts: int