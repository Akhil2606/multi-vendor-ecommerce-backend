from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.dependencies import (
    get_db,
    get_current_user
)
from app.services.report_service import (
    ReportService
)

router = APIRouter(
    prefix="/reports",
    tags=["Reports & Analytics"]
)


@router.get("/admin-dashboard")
def admin_dashboard(
    db: Session = Depends(get_db)
):

    return ReportService.admin_dashboard(
        db
    )


@router.get("/vendor-dashboard")
def vendor_dashboard(
    current_user=Depends(
        get_current_user
    ),
    db: Session = Depends(get_db)
):

    return ReportService.vendor_dashboard(
        db,
        current_user.get(
            "user_id"
        )
    )