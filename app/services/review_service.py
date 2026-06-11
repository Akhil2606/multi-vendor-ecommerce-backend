from sqlalchemy.orm import Session

from app.repository.review_repository import (
    ReviewRepository
)


class ReviewService:

    @staticmethod
    def add_review(
        db: Session,
        user_id: int,
        review_data
    ):

        review_dict = review_data.model_dump()

        review_dict["user_id"] = user_id

        return ReviewRepository.create_review(
            db,
            review_dict
        )

    @staticmethod
    def update_review(
        db: Session,
        review_id: int,
        review_data
    ):

        review = (
            ReviewRepository.get_review_by_id(
                db,
                review_id
            )
        )

        if not review:
            raise ValueError(
                "Review not found"
            )

        return ReviewRepository.update_review(
            db,
            review,
            review_data.model_dump()
        )

    @staticmethod
    def delete_review(
        db: Session,
        review_id: int
    ):

        review = (
            ReviewRepository.get_review_by_id(
                db,
                review_id
            )
        )

        if not review:
            raise ValueError(
                "Review not found"
            )

        ReviewRepository.delete_review(
            db,
            review
        )

        return {
            "message": "Review deleted successfully"
        }

    @staticmethod
    def product_reviews(
        db: Session,
        product_id: int
    ):

        return (
            ReviewRepository.get_reviews_by_product(
                db,
                product_id
            )
        )