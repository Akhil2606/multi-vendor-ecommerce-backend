from sqlalchemy.orm import Session

from app.repository.category_repository import CategoryRepository


class CategoryService:

    @staticmethod
    def create_category(
        db: Session,
        category_data
    ):

        existing = (
            CategoryRepository.get_category_by_name(
                db,
                category_data.name
            )
        )

        if existing:
            raise ValueError(
                "Category already exists"
            )

        return CategoryRepository.create_category(
            db,
            category_data.model_dump()
        )

    @staticmethod
    def get_all_categories(
        db: Session
    ):

        return CategoryRepository.get_all_categories(
            db
        )

    @staticmethod
    def update_category(
        db: Session,
        category_id: int,
        category_data
    ):

        category = (
            CategoryRepository.get_category_by_id(
                db,
                category_id
            )
        )

        if not category:
            raise ValueError(
                "Category not found"
            )

        return CategoryRepository.update_category(
            db,
            category,
            category_data.model_dump()
        )

    @staticmethod
    def delete_category(
        db: Session,
        category_id: int
    ):

        category = (
            CategoryRepository.get_category_by_id(
                db,
                category_id
            )
        )

        if not category:
            raise ValueError(
                "Category not found"
            )

        CategoryRepository.delete_category(
            db,
            category
        )

        return {
            "message": "Category deleted successfully"
        }