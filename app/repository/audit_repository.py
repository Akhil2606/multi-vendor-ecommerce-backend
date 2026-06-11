from sqlalchemy.orm import Session

from app.models.audit_log import AuditLog


class AuditRepository:

    @staticmethod
    def create_log(
        db: Session,
        user_id: int,
        action: str,
        description: str
    ):

        audit = AuditLog(
            user_id=user_id,
            action=action,
            description=description
        )

        db.add(audit)
        db.commit()
        db.refresh(audit)

        return audit

    @staticmethod
    def get_logs(
        db: Session
    ):

        return (
            db.query(AuditLog)
            .order_by(
                AuditLog.id.desc()
            )
            .all()
        )