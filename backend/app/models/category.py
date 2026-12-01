# from sqlalchemy import Column, Integer, String
# from sqlalchemy.orm import relationship
# from .database import Base


# class Category(Base):
#     __tablename__ = "categories"

#     id = Column(Integer, primary_key=True, index=True)
#     name = Column(String, unique=True, nullable=False, index=True)
#     slug = Column(String, unique=True, nullable=False, index=True)

#     products = relationship("Product", back_populates="category")

#     def __repr__(self):
#         return f"<Category(id={self.id}, name='{self.name}')>"



from typing import TYPE_CHECKING
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column, relationship
from ..database import Base


if TYPE_CHECKING:
    from .product import Product  # импорт только для подсказок типов без циклических зависимостей


class Category(Base):
    __tablename__ = "categories"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column(String, unique=True, index=True)
    slug: Mapped[str] = mapped_column(String, unique=True, index=True)

    # Для relationship также лучше сразу указать Mapped[list[...]]
    products: Mapped[list["Product"]] = relationship(back_populates="category")

    def __repr__(self) -> str:
        return f"<Category(id={self.id}, name='{self.name}')>"
