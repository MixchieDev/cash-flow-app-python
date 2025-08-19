"""
Company management API endpoints
"""
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List, Optional

from app.core.database import get_db
from app.core.security import get_current_active_user
from app.schemas.company import (
    CompanyCreate, CompanyUpdate, CompanyResponse, CompanyDetailResponse,
    ExpenseCategoryCreate, ExpenseCategoryUpdate, ExpenseCategoryResponse
)
from app.services.company_service import CompanyService
from app.models.user import User

router = APIRouter()


@router.get("/", response_model=List[CompanyResponse])
async def get_user_companies(
    current_user: User = Depends(get_current_active_user),
    db: AsyncSession = Depends(get_db)
):
    """Get all companies for the current user"""
    company_service = CompanyService(db)
    companies = await company_service.get_user_companies(current_user.id)
    return [CompanyResponse.model_validate(company) for company in companies]


@router.post("/", response_model=CompanyDetailResponse, status_code=status.HTTP_201_CREATED)
async def create_company(
    company_create: CompanyCreate,
    current_user: User = Depends(get_current_active_user),
    db: AsyncSession = Depends(get_db)
):
    """Create a new company"""
    company_service = CompanyService(db)
    company = await company_service.create_company(company_create, current_user.id)
    return await company_service.get_company_detail(company.id, current_user.id)


@router.get("/{company_id}", response_model=CompanyDetailResponse)
async def get_company(
    company_id: int,
    current_user: User = Depends(get_current_active_user),
    db: AsyncSession = Depends(get_db)
):
    """Get company details"""
    company_service = CompanyService(db)
    
    # Check if user has access to this company
    if not await company_service.user_has_access(company_id, current_user.id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Company not found"
        )
    
    company_detail = await company_service.get_company_detail(company_id, current_user.id)
    if not company_detail:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Company not found"
        )
    
    return company_detail


@router.patch("/{company_id}", response_model=CompanyDetailResponse)
async def update_company(
    company_id: int,
    company_update: CompanyUpdate,
    current_user: User = Depends(get_current_active_user),
    db: AsyncSession = Depends(get_db)
):
    """Update company information"""
    company_service = CompanyService(db)
    
    # Check if user is owner or admin
    if not await company_service.user_can_edit(company_id, current_user.id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Insufficient permissions to edit this company"
        )
    
    updated_company = await company_service.update_company(company_id, company_update)
    return await company_service.get_company_detail(company_id, current_user.id)


@router.delete("/{company_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_company(
    company_id: int,
    current_user: User = Depends(get_current_active_user),
    db: AsyncSession = Depends(get_db)
):
    """Delete company (owner only)"""
    company_service = CompanyService(db)
    
    # Check if user is owner
    company = await company_service.get_company(company_id)
    if not company or company.owner_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only company owner can delete the company"
        )
    
    await company_service.delete_company(company_id)


# Expense Categories endpoints
@router.get("/{company_id}/expense-categories", response_model=List[ExpenseCategoryResponse])
async def get_expense_categories(
    company_id: int,
    current_user: User = Depends(get_current_active_user),
    db: AsyncSession = Depends(get_db)
):
    """Get expense categories for a company"""
    company_service = CompanyService(db)
    
    if not await company_service.user_has_access(company_id, current_user.id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Company not found"
        )
    
    categories = await company_service.get_expense_categories(company_id)
    return [ExpenseCategoryResponse.model_validate(cat) for cat in categories]


@router.post("/{company_id}/expense-categories", response_model=ExpenseCategoryResponse, status_code=status.HTTP_201_CREATED)
async def create_expense_category(
    company_id: int,
    category_create: ExpenseCategoryCreate,
    current_user: User = Depends(get_current_active_user),
    db: AsyncSession = Depends(get_db)
):
    """Create a new expense category"""
    company_service = CompanyService(db)
    
    if not await company_service.user_can_edit(company_id, current_user.id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Insufficient permissions"
        )
    
    category = await company_service.create_expense_category(company_id, category_create)
    return ExpenseCategoryResponse.model_validate(category)


@router.patch("/{company_id}/expense-categories/{category_id}", response_model=ExpenseCategoryResponse)
async def update_expense_category(
    company_id: int,
    category_id: int,
    category_update: ExpenseCategoryUpdate,
    current_user: User = Depends(get_current_active_user),
    db: AsyncSession = Depends(get_db)
):
    """Update expense category"""
    company_service = CompanyService(db)
    
    if not await company_service.user_can_edit(company_id, current_user.id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Insufficient permissions"
        )
    
    category = await company_service.update_expense_category(category_id, category_update)
    if not category:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found"
        )
    
    return ExpenseCategoryResponse.model_validate(category)


@router.delete("/{company_id}/expense-categories/{category_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_expense_category(
    company_id: int,
    category_id: int,
    current_user: User = Depends(get_current_active_user),
    db: AsyncSession = Depends(get_db)
):
    """Delete expense category"""
    company_service = CompanyService(db)
    
    if not await company_service.user_can_edit(company_id, current_user.id):
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Insufficient permissions"
        )
    
    await company_service.delete_expense_category(category_id)