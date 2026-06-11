from sqlalchemy.orm import Session

from app.models.wishlist import Wishlist


class WishlistRepository:

    @staticmethod
    def create_wishlist(
        db: Session,
        wishlist_data: dict
    ):

        wishlist = Wishlist(
            **wishlist_data
        )

        db.add(wishlist)
        db.commit()
        db.refresh(wishlist)

        return wishlist

    @staticmethod
    def get_wishlist_item(
        db: Session,
        user_id: int,
        product_id: int
    ):
        return (
            db.query(Wishlist)
            .filter(
                Wishlist.user_id == user_id,
                Wishlist.product_id == product_id
            )
            .first()
        )

    @staticmethod
    def get_user_wishlist(
        db: Session,
        user_id: int
    ):
        return (
            db.query(Wishlist)
            .filter(
                Wishlist.user_id == user_id
            )
            .all()
        )

    @staticmethod
    def delete_wishlist(
        db: Session,
        wishlist: Wishlist
    ):

        db.delete(wishlist)
        db.commit()