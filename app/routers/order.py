from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.dependencies import get_db, get_current_user
from app.services.order_service import OrderService

router = APIRouter(
    prefix="/orders",
    tags=["Order Management"]
)


@router.post("/place")
def place_order(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    try:

        return OrderService.place_order(
            db,
            current_user.get("user_id")
        )

    except ValueError as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


@router.get("/history")
def order_history(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    return OrderService.order_history(
        db,
        current_user.get("user_id")
    )


@router.get("/{order_id}")
def order_details(
    order_id: int,
    db: Session = Depends(get_db)
):

    try:

        return OrderService.order_details(
            db,
            order_id
        )

    except ValueError as e:

        raise HTTPException(
            status_code=404,
            detail=str(e)
        )


@router.post("/cancel/{order_id}")
def cancel_order(
    order_id: int,
    db: Session = Depends(get_db)
):

    try:

        return OrderService.cancel_order(
            db,
            order_id
        )

    except ValueError as e:

        raise HTTPException(
            status_code=404,
            detail=str(e)
        )