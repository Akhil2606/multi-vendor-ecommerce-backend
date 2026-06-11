from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.dependencies import get_db, get_current_user
from app.schemas.product_schema import (
    ProductCreate,
    ProductUpdate
)
from app.services.product_service import ProductService

router = APIRouter(
    prefix="/products",
    tags=["Product Management"]
)


@router.post("/")
def create_product(
    product: ProductCreate,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    try:

        return ProductService.create_product(
            db,
            current_user.get("user_id"),
            product
        )

    except ValueError as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


@router.get("/")
def get_all_products(
    db: Session = Depends(get_db)
):

    return ProductService.get_all_products(
        db
    )


@router.get("/{product_id}")
def get_product(
    product_id: int,
    db: Session = Depends(get_db)
):

    try:

        return ProductService.get_product_by_id(
            db,
            product_id
        )

    except ValueError as e:

        raise HTTPException(
            status_code=404,
            detail=str(e)
        )


@router.put("/{product_id}")
def update_product(
    product_id: int,
    product: ProductUpdate,
    db: Session = Depends(get_db)
):

    try:

        return ProductService.update_product(
            db,
            product_id,
            product
        )

    except ValueError as e:

        raise HTTPException(
            status_code=404,
            detail=str(e)
        )


@router.delete("/{product_id}")
def delete_product(
    product_id: int,
    db: Session = Depends(get_db)
):

    try:

        return ProductService.delete_product(
            db,
            product_id
        )

    except ValueError as e:

        raise HTTPException(
            status_code=404,
            detail=str(e)
        )