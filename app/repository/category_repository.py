from sqlalchemy.orm import Session

from app.models.category import Category


class CategoryRepository:

    @staticmethod
    def get_category_by_name(
        db: Session,
        name: str
    ):
        return (
            db.query(Category)
            .filter(Category.name == name)
            .first()
        )

    @staticmethod
    def get_category_by_id(
        db: Session,
        category_id: int
    ):
        return (
            db.query(Category)
            .filter(Category.id == category_id)
            .first()
        )

    @staticmethod
    def get_all_categories(
        db: Session
    ):
        return db.query(Category).all()

    @staticmethod
    def create_category(
        db: Session,
        category_data: dict
    ):

        category = Category(**category_data)

        db.add(category)
        db.commit()
        db.refresh(category)

        return category

    @staticmethod
    def update_category(
        db: Session,
        category: Category,
        category_data: dict
    ):

        for key, value in category_data.items():
            setattr(category, key, value)

        db.commit()
        db.refresh(category)

        return category

    @staticmethod
    def delete_category(
        db: Session,
        category: Category
    ):

        db.delete(category)
        db.commit()