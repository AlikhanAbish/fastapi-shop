from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from ..schemas.category import CategoryCreate, CategoryResponse, CategoryUpdate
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


@router.post("", response_model=CategoryResponse, status_code=status.HTTP_201_CREATED)
def create_category(category_data: CategoryCreate, db: Session = Depends(get_db)):
    service = CategoryService(db)
    return service.create_category(category_data)


@router.patch("/{category_id}", response_model=CategoryResponse, status_code=status.HTTP_200_OK)
def update_category(category_id: int, category_data: CategoryUpdate, db: Session = Depends(get_db)):
    service = CategoryService(db)
    return service.update_category(category_id, category_data)