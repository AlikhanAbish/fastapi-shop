# from sqlalchemy import Column, Integer, String, Float, Text, DateTime, ForeignKey
# from sqlalchemy.orm import relationship
# from ..database import Base
# from datetime import datetime

# class Product(Base):
#     __tablename__ = "products"

#     id = Column(Integer, primary_key=True, index=True)
#     name = Column(String, nullable=False, index=True)
#     description = Column(Text)
#     price = Column(Float, nullable=False)
#     category_id = Column(Integer, ForeignKey("categories.id"), nullable=False)
#     image_url = Column(String)
#     created_at = Column(DateTime, default=datetime.utcnow)

#     category = relationship("Category", back_populates="products")

#     def __repr__(self):
#         return f"<Product(id={self.id}, name='{self.name}', price={self.price})>"


from datetime import datetime, timezone
from typing import TYPE_CHECKING
from sqlalchemy import ForeignKey, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship
from ..database import Base

if TYPE_CHECKING:
    from .category import Category


class Product(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    name: Mapped[str] = mapped_column(index=True)
    description: Mapped[str | None] = mapped_column(Text)
    price: Mapped[float]
    category_id: Mapped[int] = mapped_column(ForeignKey("categories.id"))
    image_url: Mapped[str | None]
    created_at: Mapped[datetime] = mapped_column(
        default=lambda: datetime.now(timezone.utc)
    )

    category: Mapped["Category"] = relationship(back_populates="products")

    def __repr__(self) -> str:
        return f"<Product(id={self.id}, name='{self.name}', price={self.price})>"
