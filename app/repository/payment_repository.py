from sqlalchemy.orm import Session

from app.models.payment import Payment


class PaymentRepository:

    @staticmethod
    def create_payment(
        db: Session,
        order_id: int,
        amount: float
    ):

        payment = Payment(
            order_id=order_id,
            amount=amount,
            payment_status="Success"
        )

        db.add(payment)
        db.commit()
        db.refresh(payment)

        return payment

    @staticmethod
    def get_payment_by_id(
        db: Session,
        payment_id: int
    ):
        return (
            db.query(Payment)
            .filter(Payment.id == payment_id)
            .first()
        )

    @staticmethod
    def get_payment_history(
        db: Session
    ):
        return db.query(Payment).all()