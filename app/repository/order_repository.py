from sqlalchemy.orm import Session

from app.models.order import Order
from app.models.order_item import OrderItem


class OrderRepository:

    @staticmethod
    def create_order(
        db: Session,
        user_id: int
    ):

        order = Order(
            user_id=user_id
        )

        db.add(order)
        db.commit()
        db.refresh(order)

        return order

    @staticmethod
    def create_order_item(
        db: Session,
        order_id: int,
        product_id: int,
        quantity: int,
        price: float
    ):

        order_item = OrderItem(
            order_id=order_id,
            product_id=product_id,
            quantity=quantity,
            price=price
        )

        db.add(order_item)
        db.commit()
        db.refresh(order_item)

        return order_item

    @staticmethod
    def get_order_by_id(
        db: Session,
        order_id: int
    ):
        return (
            db.query(Order)
            .filter(Order.id == order_id)
            .first()
        )

    @staticmethod
    def get_order_history(
        db: Session,
        user_id: int
    ):
        return (
            db.query(Order)
            .filter(Order.user_id == user_id)
            .all()
        )

    @staticmethod
    def get_order_items(
        db: Session,
        order_id: int
    ):
        return (
            db.query(OrderItem)
            .filter(
                OrderItem.order_id == order_id
            )
            .all()
        )

    @staticmethod
    def cancel_order(
        db: Session,
        order: Order
    ):

        order.status = "Cancelled"

        db.commit()
        db.refresh(order)

        return order