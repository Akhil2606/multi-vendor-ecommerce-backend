from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.dependencies import get_db
from app.schemas.payment_schema import CreatePayment
from app.services.payment_service import PaymentService

router = APIRouter(
    prefix="/payments",
    tags=["Payment Management"]
)


@router.post("/create")
def create_payment(
    payment: CreatePayment,
    db: Session = Depends(get_db)
):

    try:

        return PaymentService.create_payment(
            db,
            payment.order_id
        )

    except ValueError as e:

        raise HTTPException(
            status_code=404,
            detail=str(e)
        )


@router.get("/history")
def payment_history(
    db: Session = Depends(get_db)
):

    return PaymentService.payment_history(
        db
    )


@router.get("/{payment_id}")
def payment_details(
    payment_id: int,
    db: Session = Depends(get_db)
):

    try:

        return PaymentService.payment_details(
            db,
            payment_id
        )

    except ValueError as e:

        raise HTTPException(
            status_code=404,
            detail=str(e)
        )