from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.dependencies import get_db
from app.schemas.category_schema import (
    CategoryCreate,
    CategoryUpdate
)
from app.services.category_service import CategoryService

router = APIRouter(
    prefix="/categories",
    tags=["Category Management"]
)


@router.post("/")
def create_category(
    category: CategoryCreate,
    db: Session = Depends(get_db)
):

    try:
        return CategoryService.create_category(
            db,
            category
        )

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


@router.get("/")
def get_categories(
    db: Session = Depends(get_db)
):

    return CategoryService.get_all_categories(
        db
    )


@router.put("/{category_id}")
def update_category(
    category_id: int,
    category: CategoryUpdate,
    db: Session = Depends(get_db)
):

    try:
        return CategoryService.update_category(
            db,
            category_id,
            category
        )

    except ValueError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e)
        )


@router.delete("/{category_id}")
def delete_category(
    category_id: int,
    db: Session = Depends(get_db)
):

    try:
        return CategoryService.delete_category(
            db,
            category_id
        )

    except ValueError as e:
        raise HTTPException(
            status_code=404,
            detail=str(e)
        )