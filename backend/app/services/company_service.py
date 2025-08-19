"""
Company service for organization management
"""
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from sqlalchemy.orm import selectinload
from typing import List, Optional

from app.models.company import Company, ExpenseCategory, company_users
from app.models.user import User
from app.schemas.company import CompanyCreate, CompanyUpdate, CompanyDetailResponse, ExpenseCategoryCreate, ExpenseCategoryUpdate


class CompanyService:
    """Company service class"""
    
    def __init__(self, db: AsyncSession):
        self.db = db
    
    async def get_user_companies(self, user_id: int) -> List[Company]:
        """Get all companies for a user"""
        result = await self.db.execute(
            select(Company)
            .join(company_users)
            .where(company_users.c.user_id == user_id)
            .where(Company.is_active == True)
            .options(selectinload(Company.owner))
        )
        return result.scalars().all()
    
    async def create_company(self, company_create: CompanyCreate, owner_id: int) -> Company:
        """Create a new company"""
        company = Company(**company_create.model_dump(), owner_id=owner_id)
        
        self.db.add(company)
        await self.db.flush()  # Get company ID
        
        # Add owner as company member
        await self.db.execute(
            company_users.insert().values(
                company_id=company.id,
                user_id=owner_id,
                role="owner"
            )
        )
        
        # Create default expense categories
        default_categories = [
            {"name": "Salaries", "color": "#3B82F6"},
            {"name": "Rent", "color": "#EF4444"},
            {"name": "Utilities", "color": "#F59E0B"},
            {"name": "Supplies", "color": "#10B981"},
            {"name": "Marketing", "color": "#8B5CF6"},
            {"name": "Other", "color": "#6B7280"}
        ]
        
        for cat_data in default_categories:
            category = ExpenseCategory(**cat_data, company_id=company.id)
            self.db.add(category)
        
        await self.db.commit()
        await self.db.refresh(company)
        return company
    
    async def get_company(self, company_id: int) -> Optional[Company]:
        """Get company by ID"""
        result = await self.db.execute(
            select(Company)
            .where(Company.id == company_id)
            .options(selectinload(Company.owner))
        )
        return result.scalar_one_or_none()
    
    async def get_company_detail(self, company_id: int, user_id: int) -> Optional[CompanyDetailResponse]:
        """Get detailed company information"""
        company = await self.get_company(company_id)
        if not company:
            return None
        
        # Count related entities
        # TODO: Implement counts for customers, expenses, current balance
        
        return CompanyDetailResponse(
            **company.__dict__,
            owner=company.owner,
            user_count=1,  # TODO: Get actual count
            customer_count=0,  # TODO: Get actual count
            expense_count=0,  # TODO: Get actual count
            current_balance=company.starting_balance  # TODO: Calculate actual balance
        )
    
    async def user_has_access(self, company_id: int, user_id: int) -> bool:
        """Check if user has access to company"""
        result = await self.db.execute(
            select(company_users)
            .where(company_users.c.company_id == company_id)
            .where(company_users.c.user_id == user_id)
        )
        return result.first() is not None
    
    async def user_can_edit(self, company_id: int, user_id: int) -> bool:
        """Check if user can edit company (owner or admin)"""
        result = await self.db.execute(
            select(company_users.c.role)
            .where(company_users.c.company_id == company_id)
            .where(company_users.c.user_id == user_id)
        )
        row = result.first()
        return row is not None and row.role in ["owner", "admin"]
    
    async def update_company(self, company_id: int, company_update: CompanyUpdate) -> Company:
        """Update company information"""
        company = await self.get_company(company_id)
        if not company:
            raise ValueError("Company not found")
        
        update_data = company_update.model_dump(exclude_unset=True)
        for field, value in update_data.items():
            setattr(company, field, value)
        
        await self.db.commit()
        await self.db.refresh(company)
        return company
    
    async def delete_company(self, company_id: int):
        """Soft delete company"""
        company = await self.get_company(company_id)
        if company:
            company.is_active = False
            await self.db.commit()
    
    # Expense category methods
    async def get_expense_categories(self, company_id: int) -> List[ExpenseCategory]:
        """Get expense categories for company"""
        result = await self.db.execute(
            select(ExpenseCategory)
            .where(ExpenseCategory.company_id == company_id)
            .order_by(ExpenseCategory.name)
        )
        return result.scalars().all()
    
    async def create_expense_category(self, company_id: int, category_create: ExpenseCategoryCreate) -> ExpenseCategory:
        """Create expense category"""
        category = ExpenseCategory(**category_create.model_dump(), company_id=company_id)
        self.db.add(category)
        await self.db.commit()
        await self.db.refresh(category)
        return category
    
    async def update_expense_category(self, category_id: int, category_update: ExpenseCategoryUpdate) -> Optional[ExpenseCategory]:
        """Update expense category"""
        result = await self.db.execute(select(ExpenseCategory).where(ExpenseCategory.id == category_id))
        category = result.scalar_one_or_none()
        
        if category:
            update_data = category_update.model_dump(exclude_unset=True)
            for field, value in update_data.items():
                setattr(category, field, value)
            
            await self.db.commit()
            await self.db.refresh(category)
        
        return category
    
    async def delete_expense_category(self, category_id: int):
        """Delete expense category"""
        result = await self.db.execute(select(ExpenseCategory).where(ExpenseCategory.id == category_id))
        category = result.scalar_one_or_none()
        
        if category:
            await self.db.delete(category)
            await self.db.commit()