from sqlalchemy.orm import Session

from app.repository.audit_repository import (
    AuditRepository
)


class AuditService:

    @staticmethod
    def create_log(
        db: Session,
        user_id: int,
        action: str,
        description: str
    ):

        return AuditRepository.create_log(
            db,
            user_id,
            action,
            description
        )

    @staticmethod
    def get_logs(
        db: Session
    ):

        return AuditRepository.get_logs(
            db
        )