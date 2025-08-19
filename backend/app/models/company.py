"""
Company model for multi-tenant organization
"""
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Numeric, ForeignKey, Table, Text
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship

from app.core.database import Base


# Association table for many-to-many relationship between companies and users
company_users = Table(
    'company_users',
    Base.metadata,
    Column('company_id', Integer, ForeignKey('companies.id', ondelete='CASCADE'), primary_key=True),
    Column('user_id', Integer, ForeignKey('users.id', ondelete='CASCADE'), primary_key=True),
    Column('role', String(20), default='member'),  # owner, admin, member
    Column('created_at', DateTime(timezone=True), server_default=func.now())
)


class Company(Base):
    """Company model"""
    __tablename__ = "companies"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    description = Column(Text, nullable=True)
    
    # Financial settings
    starting_balance = Column(Numeric(15, 2), default=0)
    low_cash_threshold = Column(Numeric(15, 2), default=50000)
    vat_enabled = Column(Boolean, default=True)
    vat_rate = Column(Numeric(5, 4), default=0.12)  # 12% for Philippines
    
    # Currency settings
    currency_code = Column(String(3), default="PHP")
    currency_symbol = Column(String(5), default="₱")
    
    # Company details
    address = Column(Text, nullable=True)
    phone = Column(String(20), nullable=True)
    email = Column(String(255), nullable=True)
    website = Column(String(255), nullable=True)
    tax_id = Column(String(50), nullable=True)
    
    # Ownership
    owner_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    is_active = Column(Boolean, default=True)
    
    # Relationships
    owner = relationship("User", back_populates="owned_companies")
    users = relationship("User", secondary=company_users, back_populates="companies")
    customers = relationship("Customer", back_populates="company", cascade="all, delete-orphan")
    expenses = relationship("Expense", back_populates="company", cascade="all, delete-orphan")
    expense_categories = relationship("ExpenseCategory", back_populates="company", cascade="all, delete-orphan")
    transactions = relationship("Transaction", back_populates="company", cascade="all, delete-orphan")
    
    def __repr__(self):
        return f"<Company(id={self.id}, name='{self.name}')>"


class ExpenseCategory(Base):
    """Expense categories for organizing expenses"""
    __tablename__ = "expense_categories"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(100), nullable=False)
    description = Column(Text, nullable=True)
    color = Column(String(7), nullable=True)  # Hex color code
    company_id = Column(Integer, ForeignKey("companies.id"), nullable=False)
    
    # Timestamps
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationships
    company = relationship("Company", back_populates="expense_categories")
    expenses = relationship("Expense", back_populates="category")
    
    def __repr__(self):
        return f"<ExpenseCategory(id={self.id}, name='{self.name}')>"