from pydantic import Basemodel, Field, ConfigDict
from typing import List, Optional


class CartItemBase(BaseModel):
    product_id: int = Field(..., description="ID of the product in the cart")
    quantity: int = Field(..., gt=0, description="Quantity of the product in the cart")


class CartItemCreate(CartItemBase):
    pass


class CartItemUpdate(BaseModel):
    product_id: int = Field(..., description="ID of the product in the cart")
    quantity: int = Field(..., gt=0, description="Updated quantity of the product in the cart")


class CartItem(BaseModel):
    product_id: int
    name: str = Field(..., description="Product name")
    price: float = Field(..., description="Product price")
    quantity: int = Field(..., description="Quantity in cart")
    subtotal: float = Field(...,
                        description="Total price for this item (price * quantity)")
    image_url: Optional[str] = Field(None, description="Product image URL")


class CartResponse(BaseModel):
    items: list[CartItem] = Field(..., description="List of items in cart")
    total: float = Field(..., description="Total cart price")
    items_count: int = Field(..., description="Total number of items in cart")