from sqlalchemy.orm import Session

from app.repository.cart_repository import CartRepository


class CartService:

    @staticmethod
    def add_to_cart(
        db: Session,
        user_id: int,
        cart_data
    ):

        cart = CartRepository.get_cart_by_user_id(
            db,
            user_id
        )

        if not cart:
            cart = CartRepository.create_cart(
                db,
                user_id
            )

        existing_item = CartRepository.get_cart_item(
            db,
            cart.id,
            cart_data.product_id
        )

        if existing_item:

            quantity = (
                existing_item.quantity
                + cart_data.quantity
            )

            return CartRepository.update_cart_item(
                db,
                existing_item,
                quantity
            )

        return CartRepository.add_cart_item(
            db,
            cart.id,
            cart_data.product_id,
            cart_data.quantity
        )

    @staticmethod
    def update_quantity(
        db: Session,
        user_id: int,
        cart_data
    ):

        cart = CartRepository.get_cart_by_user_id(
            db,
            user_id
        )

        if not cart:
            raise ValueError(
                "Cart not found"
            )

        cart_item = CartRepository.get_cart_item(
            db,
            cart.id,
            cart_data.product_id
        )

        if not cart_item:
            raise ValueError(
                "Product not found in cart"
            )

        return CartRepository.update_cart_item(
            db,
            cart_item,
            cart_data.quantity
        )

    @staticmethod
    def remove_from_cart(
        db: Session,
        user_id: int,
        cart_data
    ):

        cart = CartRepository.get_cart_by_user_id(
            db,
            user_id
        )

        if not cart:
            raise ValueError(
                "Cart not found"
            )

        cart_item = CartRepository.get_cart_item(
            db,
            cart.id,
            cart_data.product_id
        )

        if not cart_item:
            raise ValueError(
                "Product not found in cart"
            )

        CartRepository.remove_cart_item(
            db,
            cart_item
        )

        return {
            "message": "Product removed from cart"
        }

    @staticmethod
    def view_cart(
        db: Session,
        user_id: int
    ):

        cart = CartRepository.get_cart_by_user_id(
            db,
            user_id
        )

        if not cart:
            return []

        return CartRepository.get_cart_items(
            db,
            cart.id
        )