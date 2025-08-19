"""
Transaction model for recording all cash flow activities
"""
from sqlalchemy import Column, Integer, String, DateTime, Numeric, ForeignKey, Text, Boolean
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.postgresql import ENUM
import enum

from app.core.database import Base


class TransactionType(str, enum.Enum):
    """Transaction type options"""
    INCOME = "income"
    EXPENSE = "expense"
    TRANSFER = "transfer"
    ADJUSTMENT = "adjustment"


class TransactionSource(str, enum.Enum):
    """Transaction source options"""
    MANUAL = "manual"
    SCHEDULED = "scheduled"
    IMPORTED = "imported"
    AUTOMATED = "automated"


class Transaction(Base):
    """Transaction model"""
    __tablename__ = "transactions"
    
    id = Column(Integer, primary_key=True, index=True)
    description = Column(String(500), nullable=False)
    amount = Column(Numeric(15, 2), nullable=False)
    type = Column(ENUM(TransactionType), nullable=False)
    source = Column(ENUM(TransactionSource), default=TransactionSource.MANUAL)
    
    # Date fields
    date = Column(DateTime(timezone=True), nullable=False)  # Transaction date
    created_at = Column(DateTime(timezone=True), server_default=func.now())  # Record creation
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # References to related entities
    customer_id = Column(Integer, ForeignKey("customers.id"), nullable=True)
    expense_id = Column(Integer, ForeignKey("expenses.id"), nullable=True)
    company_id = Column(Integer, ForeignKey("companies.id"), nullable=False)
    
    # Scheduled payment tracking
    scheduled_payment_id = Column(Integer, nullable=True)  # Reference to scheduled payment
    
    # Additional metadata
    notes = Column(Text, nullable=True)
    reference_number = Column(String(100), nullable=True)
    tags = Column(Text, nullable=True)  # JSON string of tags
    
    # Flags
    is_recurring = Column(Boolean, default=False)
    is_reconciled = Column(Boolean, default=True)
    
    # Relationships
    company = relationship("Company", back_populates="transactions")
    customer = relationship("Customer", back_populates="transactions")
    expense = relationship("Expense", back_populates="transactions")
    
    def __repr__(self):
        return f"<Transaction(id={self.id}, type='{self.type}', amount={self.amount}, date='{self.date}')>"
    
    @property
    def signed_amount(self) -> float:
        """Return amount with appropriate sign based on transaction type"""
        multiplier = 1 if self.type in [TransactionType.INCOME] else -1
        return float(self.amount) * multiplier