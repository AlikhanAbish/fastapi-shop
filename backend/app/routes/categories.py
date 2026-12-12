from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from backend.app.schemas import CategoryCreate, CategoryResponse
from ..services.category_service import CategoryService
from ..database import get_db
from typing import List


router = APIRouter(
    prefix="/api/categories",
    tags=["Categories"]
    )


@router.get("", response_model=List[CategoryResponse], status_code=status.HTTP_200_OK)
def get_categories(db: Session = Depends(get_db)):
    service = CategoryService(db)
    return service.get_all_categories()


@router.get("/{category_id}", response_model=CategoryResponse, status_code=status.HTTP_200_OK)
def get_category(category_id: int, db: Session = Depends(get_db)):
    service = CategoryService(db)
    return service.get_category_by_id(category_id)