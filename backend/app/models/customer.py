"""
Customer model for managing payment schedules and customer data
"""
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Numeric, ForeignKey, Text, Date
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import ENUM
import enum

from app.core.database import Base


class PaymentFrequency(str, enum.Enum):
    """Payment frequency options"""
    ONE_TIME = "one-time"
    DAILY = "daily"
    WEEKLY = "weekly"
    BI_WEEKLY = "bi-weekly"
    SEMI_MONTHLY = "semi-monthly"
    MONTHLY = "monthly"
    BI_MONTHLY = "bi-monthly"
    QUARTERLY = "quarterly"
    SEMI_ANNUALLY = "semi-annually"
    ANNUALLY = "annually"


class CustomerStatus(str, enum.Enum):
    """Customer status options"""
    ACTIVE = "active"
    INACTIVE = "inactive"
    SUSPENDED = "suspended"
    ARCHIVED = "archived"


class PaymentStatus(str, enum.Enum):
    """Payment status options"""
    ON_TIME = "on-time"
    OVERDUE = "overdue"
    PAID = "paid"
    PENDING = "pending"


class Customer(Base):
    """Customer model"""
    __tablename__ = "customers"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    email = Column(String(255), nullable=True)
    phone = Column(String(20), nullable=True)
    address = Column(Text, nullable=True)
    
    # Payment details
    amount = Column(Numeric(15, 2), nullable=False)
    frequency = Column(ENUM(PaymentFrequency), nullable=False)
    payment_date = Column(Integer, nullable=True)  # Day of month (1-31)
    one_time_payment_date = Column(Date, nullable=True)  # For one-time payments
    
    # VAT and tax
    vat_applicable = Column(Boolean, default=True)
    
    # Status and tracking
    status = Column(ENUM(CustomerStatus), default=CustomerStatus.ACTIVE)
    last_paid = Column(Date, nullable=True)
    remarks = Column(Text, nullable=True)
    
    # Category/classification
    category = Column(String(50), nullable=True)  # Enterprise, Business, Professional, Starter
    
    # Company relationship
    company_id = Column(Integer, ForeignKey("companies.id"), nullable=False)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    company = relationship("Company", back_populates="customers")
    transactions = relationship("Transaction", back_populates="customer")
    
    def __repr__(self):
        return f"<Customer(id={self.id}, name='{self.name}', amount={self.amount})>"
    
    @property
    def total_amount(self) -> float:
        """Calculate total amount including VAT"""
        if self.vat_applicable and self.company:
            return float(self.amount * (1 + self.company.vat_rate))
        return float(self.amount)
    
    @property
    def vat_amount(self) -> float:
        """Calculate VAT amount"""
        if self.vat_applicable and self.company:
            return float(self.amount * self.company.vat_rate)
        return 0.0