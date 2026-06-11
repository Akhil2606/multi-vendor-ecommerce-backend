from sqlalchemy.orm import Session

from app.repository.report_repository import (
    ReportRepository
)


class ReportService:

    @staticmethod
    def admin_dashboard(
        db: Session
    ):

        return (
            ReportRepository.admin_dashboard(
                db
            )
        )

    @staticmethod
    def vendor_dashboard(
        db: Session,
        vendor_id: int
    ):

        return (
            ReportRepository.vendor_dashboard(
                db,
                vendor_id
            )
        )