from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.dependencies import get_db, get_current_user
from app.schemas.wishlist_schema import (
    AddWishlist,
    RemoveWishlist
)
from app.services.wishlist_service import (
    WishlistService
)

router = APIRouter(
    prefix="/wishlist",
    tags=["Wishlist Management"]
)


@router.post("/add")
def add_wishlist(
    wishlist: AddWishlist,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    try:

        return WishlistService.add_wishlist(
            db,
            current_user.get("user_id"),
            wishlist
        )

    except ValueError as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


@router.delete("/remove")
def remove_wishlist(
    wishlist: RemoveWishlist,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    try:

        return WishlistService.remove_wishlist(
            db,
            current_user.get("user_id"),
            wishlist
        )

    except ValueError as e:

        raise HTTPException(
            status_code=404,
            detail=str(e)
        )


@router.get("/view")
def view_wishlist(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    return WishlistService.view_wishlist(
        db,
        current_user.get("user_id")
    )