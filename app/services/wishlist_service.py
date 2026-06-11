from sqlalchemy.orm import Session

from app.repository.wishlist_repository import (
    WishlistRepository
)


class WishlistService:

    @staticmethod
    def add_wishlist(
        db: Session,
        user_id: int,
        wishlist_data
    ):

        existing = (
            WishlistRepository.get_wishlist_item(
                db,
                user_id,
                wishlist_data.product_id
            )
        )

        if existing:
            raise ValueError(
                "Product already in wishlist"
            )

        wishlist_dict = (
            wishlist_data.model_dump()
        )

        wishlist_dict["user_id"] = user_id

        return WishlistRepository.create_wishlist(
            db,
            wishlist_dict
        )

    @staticmethod
    def remove_wishlist(
        db: Session,
        user_id: int,
        wishlist_data
    ):

        wishlist = (
            WishlistRepository.get_wishlist_item(
                db,
                user_id,
                wishlist_data.product_id
            )
        )

        if not wishlist:
            raise ValueError(
                "Wishlist item not found"
            )

        WishlistRepository.delete_wishlist(
            db,
            wishlist
        )

        return {
            "message": "Wishlist item removed successfully"
        }

    @staticmethod
    def view_wishlist(
        db: Session,
        user_id: int
    ):

        return WishlistRepository.get_user_wishlist(
            db,
            user_id
        )