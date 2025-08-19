"""
Expense model for managing recurring and one-time expenses
"""
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Numeric, ForeignKey, Text, Date
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import ENUM

from app.core.database import Base
from app.models.customer import PaymentFrequency


class Expense(Base):
    """Expense model"""
    __tablename__ = "expenses"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    amount = Column(Numeric(15, 2), nullable=False)
    
    # Payment scheduling
    frequency = Column(ENUM(PaymentFrequency), nullable=False)
    payment_date = Column(Integer, nullable=True)  # Day of month (1-31)
    one_time_payment_date = Column(Date, nullable=True)  # For one-time expenses
    
    # Vendor information
    vendor_name = Column(String(255), nullable=True)
    vendor_contact = Column(String(255), nullable=True)
    vendor_address = Column(Text, nullable=True)
    
    # Category and company relationships
    category_id = Column(Integer, ForeignKey("expense_categories.id"), nullable=True)
    company_id = Column(Integer, ForeignKey("companies.id"), nullable=False)
    
    # Status
    is_active = Column(Boolean, default=True)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    company = relationship("Company", back_populates="expenses")
    category = relationship("ExpenseCategory", back_populates="expenses")
    transactions = relationship("Transaction", back_populates="expense")
    
    def __repr__(self):
        return f"<Expense(id={self.id}, name='{self.name}', amount={self.amount})>"