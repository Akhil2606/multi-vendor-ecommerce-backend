from sqlalchemy.orm import Session

from app.repository.payment_repository import PaymentRepository
from app.repository.order_repository import OrderRepository


class PaymentService:

    @staticmethod
    def create_payment(
        db: Session,
        order_id: int
    ):

        order = OrderRepository.get_order_by_id(
            db,
            order_id
        )

        if not order:
            raise ValueError(
                "Order not found"
            )

        order_items = OrderRepository.get_order_items(
            db,
            order_id
        )

        total_amount = 0

        for item in order_items:
            total_amount += (
                item.price * item.quantity
            )

        return PaymentRepository.create_payment(
            db,
            order_id,
            total_amount
        )

    @staticmethod
    def payment_history(
        db: Session
    ):

        return PaymentRepository.get_payment_history(
            db
        )

    @staticmethod
    def payment_details(
        db: Session,
        payment_id: int
    ):

        payment = (
            PaymentRepository.get_payment_by_id(
                db,
                payment_id
            )
        )

        if not payment:
            raise ValueError(
                "Payment not found"
            )

        return payment