from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.dependencies import get_db, get_current_user
from app.schemas.vendor_schema import (
    VendorCreate,
    VendorUpdate
)
from app.services.vendor_service import VendorService

router = APIRouter(
    prefix="/vendors",
    tags=["Vendor Management"]
)


@router.post("/create-profile")
def create_vendor_profile(
    vendor: VendorCreate,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    try:

        return VendorService.create_vendor_profile(
            db,
            current_user.get("user_id"),
            vendor
        )

    except ValueError as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )


@router.get("/profile")
def get_vendor_profile(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    try:

        return VendorService.get_vendor_profile(
            db,
            current_user.get("user_id")
        )

    except ValueError as e:

        raise HTTPException(
            status_code=404,
            detail=str(e)
        )


@router.put("/update-profile")
def update_vendor_profile(
    vendor: VendorUpdate,
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    try:

        return VendorService.update_vendor_profile(
            db,
            current_user.get("user_id"),
            vendor
        )

    except ValueError as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )
    

@router.get("/dashboard")
def vendor_dashboard(
    current_user=Depends(get_current_user),
    db: Session = Depends(get_db)
):

    try:

        return VendorService.vendor_dashboard(
            db,
            current_user.get("user_id")
        )

    except ValueError as e:

        raise HTTPException(
            status_code=404,
            detail=str(e)
        )