from sqlalchemy.orm import Session

from app.models.inventory_log import InventoryLog
from app.models.product import Product


class InventoryRepository:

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
    def update_product_quantity(
        db: Session,
        product: Product,
        quantity: int
    ):

        product.quantity = quantity

        db.commit()
        db.refresh(product)

        return product

    @staticmethod
    def create_inventory_log(
        db: Session,
        product_id: int,
        quantity: int,
        action: str
    ):

        log = InventoryLog(
            product_id=product_id,
            quantity=quantity,
            action=action
        )

        db.add(log)
        db.commit()
        db.refresh(log)

        return log

    @staticmethod
    def get_inventory_history(
        db: Session
    ):
        return (
            db.query(InventoryLog)
            .all()
        )