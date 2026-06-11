from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.dependencies import get_db, get_current_user
from app.schemas.cart_schema import (
    AddToCart,
    UpdateCartQuantity,
    RemoveFromCart
)
from app.services.cart_service import CartService

router = APIRouter(
    prefix="/cart",
    tags=["Cart Management"]
)


@router.post("/add")
def add_to_cart(
    cart: AddToCart,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    try:

        return CartService.add_to_cart(
            db,
            current_user.get("user_id"),
            cart
        )

    except ValueError as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


@router.put("/update-quantity")
def update_quantity(
    cart: UpdateCartQuantity,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    try:

        return CartService.update_quantity(
            db,
            current_user.get("user_id"),
            cart
        )

    except ValueError as e:

        raise HTTPException(
            status_code=404,
            detail=str(e)
        )


@router.delete("/remove")
def remove_from_cart(
    cart: RemoveFromCart,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    try:

        return CartService.remove_from_cart(
            db,
            current_user.get("user_id"),
            cart
        )

    except ValueError as e:

        raise HTTPException(
            status_code=404,
            detail=str(e)
        )


@router.get("/view")
def view_cart(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    return CartService.view_cart(
        db,
        current_user.get("user_id")
    )