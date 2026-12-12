from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from ..schemas.cart import CartItemUpdate, CartItemCreate, CartResponse
from backend.app.services.cart_services import CartService
from backend.app.database import get_db
from typing import Dict
from pydantic import BaseModel


router = APIRouter(
    prefix="api/carts",
    tags="carts"
)


class AddToCartRequest(BaseModel):
    product_id: int
    quantity: int
    cart: Dict[int, int] = {}


class UpdateCartRequest(BaseModel):
    product_id: int
    quantity: int
    cart: Dict[int, int] = {}


class RemoveFromCart(BaseModel):
    cart: Dict[int, int] = {}


@router.post("/add", status_code=status.HTTP_200_OK)
def add_to_cart(request: AddToCartRequest, db: Session = Depends(get_db)):
    service = CartService
    item = CartItemCreate(product_id=request.product_id, quantity=request.quantity)
    updated_cart = service.add_to_cart(cart=request.cart, item=item)
    return {"cart": updated_cart}


@router.get("", response_model=CartResponse, status_code=status.HTTP_200_OK)
def get_cart(cart: Dict[int, int] = {}, db: Session = Depends(get_db)):
    service = CartService(db)
    cart_details = service.get_cart_details(cart_data=cart)
    return cart_details


@router.put("/update", status_code=status.HTTP_200_OK)
def update_cart_item(request: UpdateCartRequest, db: Session = Depends(get_db)):
    service = CartService(db)
    item = CartItemUpdate(product_id=request.product_id, quantity=request.quantity)
    updated_cart = service.update_cart_item(request.cart, item)
    return {"cart": updated_item}


@router.delete("/remove/{product_id}", status_code=status.HTTP_200_OK)
def remove_from_cart(request: RemoveFromCart, product_id: int, db: Session = Depends(get_db)):
    service = CartService(db)
    updated_cart = service.remove_from_cart(request.cart, product_id)
    return {"cart": updated_cart}