from sqlalchemy.orm import Session
from typing import List, Optional
from ..models.category import Category
from ..schemas.category import CategoryCreate, CategoryUpdate


class CategoryRepository:
    def __init__(self, db:Session):
        self.db = db

    def get_all(self) -> List[Category]:
        return self.db.query(Category).all()

    def get_by_id(self, category_id: int) -> Optional[Category]:
        return self.db.query(Category).filter(Category.id == category_id).first()

    def get_by_slug(self, slug: str) -> Optional[Category]:
        return self.db.query(Category).filter(Category.slug == slug).first()

    def create(self, category_create: CategoryCreate) -> Category:
        db_category = Category(**category_create.model_dump())
        self.db.add(db_category)
        self.db.commit()
        self.db.refresh(db_category)
        return db_category

    def update(self, category_id: int, category_update: CategoryUpdate) -> Optional[Category]:
        db_category = self.get_by_id(category_id)
        if not db_category:
            return None
        for field, value in category_update.model_dump(exclude_unset=True).items():
            setattr(db_category, field, value)
        self.db.commit()
        self.db.refresh(db_category)
        return db_category