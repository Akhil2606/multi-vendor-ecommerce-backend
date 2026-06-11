from sqlalchemy.orm import Session

from app.models.review import Review


class ReviewRepository:

    @staticmethod
    def create_review(
        db: Session,
        review_data: dict
    ):

        review = Review(**review_data)

        db.add(review)
        db.commit()
        db.refresh(review)

        return review

    @staticmethod
    def get_review_by_id(
        db: Session,
        review_id: int
    ):
        return (
            db.query(Review)
            .filter(Review.id == review_id)
            .first()
        )

    @staticmethod
    def get_reviews_by_product(
        db: Session,
        product_id: int
    ):
        return (
            db.query(Review)
            .filter(
                Review.product_id == product_id
            )
            .all()
        )

    @staticmethod
    def update_review(
        db: Session,
        review: Review,
        review_data: dict
    ):

        for key, value in review_data.items():
            setattr(review, key, value)

        db.commit()
        db.refresh(review)

        return review

    @staticmethod
    def delete_review(
        db: Session,
        review: Review
    ):

        db.delete(review)
        db.commit()