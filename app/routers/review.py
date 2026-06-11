from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.dependencies import get_db, get_current_user
from app.schemas.review_schema import (
    AddReview,
    UpdateReview
)
from app.services.review_service import (
    ReviewService
)

router = APIRouter(
    prefix="/reviews",
    tags=["Reviews & Ratings"]
)


@router.post("/add")
def add_review(
    review: AddReview,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    try:

        return ReviewService.add_review(
            db,
            current_user.get("user_id"),
            review
        )

    except ValueError as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


@router.put("/{review_id}")
def update_review(
    review_id: int,
    review: UpdateReview,
    db: Session = Depends(get_db)
):

    try:

        return ReviewService.update_review(
            db,
            review_id,
            review
        )

    except ValueError as e:

        raise HTTPException(
            status_code=404,
            detail=str(e)
        )


@router.delete("/{review_id}")
def delete_review(
    review_id: int,
    db: Session = Depends(get_db)
):

    try:

        return ReviewService.delete_review(
            db,
            review_id
        )

    except ValueError as e:

        raise HTTPException(
            status_code=404,
            detail=str(e)
        )


@router.get("/product/{product_id}")
def product_reviews(
    product_id: int,
    db: Session = Depends(get_db)
):

    return ReviewService.product_reviews(
        db,
        product_id
    )