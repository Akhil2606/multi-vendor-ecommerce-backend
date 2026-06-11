from sqlalchemy.orm import Session

from app.models.product import Product


class ProductRepository:

    @staticmethod
    def get_product_by_id(
        db: Session,
        product_id: int
    ):
        return (
            db.query(Product)
            .filter(Product.id == product_id)
            .first()
        )

    @staticmethod
    def get_all_products(
        db: Session
    ):
        return db.query(Product).all()

    @staticmethod
    def create_product(
        db: Session,
        product_data: dict
    ):

        product = Product(**product_data)

        db.add(product)
        db.commit()
        db.refresh(product)

        return product

    @staticmethod
    def update_product(
        db: Session,
        product: Product,
        product_data: dict
    ):

        for key, value in product_data.items():
            setattr(product, key, value)

        db.commit()
        db.refresh(product)

        return product

    @staticmethod
    def delete_product(
        db: Session,
        product: Product
    ):

        db.delete(product)
        db.commit()