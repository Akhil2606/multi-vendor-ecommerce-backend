from sqlalchemy.orm import Session

from app.repository.order_repository import OrderRepository
from app.repository.cart_repository import CartRepository
from app.repository.product_repository import ProductRepository
from app.services.audit_service import AuditService


class OrderService:

    @staticmethod
    def place_order(
        db: Session,
        user_id: int
    ):

        cart = CartRepository.get_cart_by_user_id(
            db,
            user_id
        )

        if not cart:
            raise ValueError(
                "Cart not found"
            )

        cart_items = CartRepository.get_cart_items(
            db,
            cart.id
        )

        if not cart_items:
            raise ValueError(
                "Cart is empty"
            )

        order = OrderRepository.create_order(
            db,
            user_id
        )

        for item in cart_items:

            product = (
                ProductRepository.get_product_by_id(
                    db,
                    item.product_id
                )
            )

            OrderRepository.create_order_item(
                db,
                order.id,
                item.product_id,
                item.quantity,
                product.price
            )

        AuditService.create_log(
            db=db,
            user_id=user_id,
            action="ORDER_CREATE",
            description=f"Order {order.id} created"
        )

        return {
            "message": "Order placed successfully",
            "order_id": order.id
        }

    @staticmethod
    def order_history(
        db: Session,
        user_id: int
    ):

        return OrderRepository.get_order_history(
            db,
            user_id
        )

    @staticmethod
    def order_details(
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

        return OrderRepository.get_order_items(
            db,
            order_id
        )

    @staticmethod
    def cancel_order(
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

        AuditService.create_log(
            db=db,
            user_id=order.user_id,
            action="ORDER_CANCEL",
            description=f"Order {order.id} cancelled"
        )

        return OrderRepository.cancel_order(
            db,
            order
        )