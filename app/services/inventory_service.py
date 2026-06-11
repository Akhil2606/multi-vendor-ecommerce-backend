from sqlalchemy.orm import Session

from app.repository.inventory_repository import (
    InventoryRepository
)


class InventoryService:

    @staticmethod
    def stock_in(
        db: Session,
        inventory_data
    ):

        product = (
            InventoryRepository.get_product_by_id(
                db,
                inventory_data.product_id
            )
        )

        if not product:
            raise ValueError(
                "Product not found"
            )

        new_quantity = (
            product.quantity
            + inventory_data.quantity
        )

        InventoryRepository.update_product_quantity(
            db,
            product,
            new_quantity
        )

        return InventoryRepository.create_inventory_log(
            db,
            inventory_data.product_id,
            inventory_data.quantity,
            "STOCK_IN"
        )

    @staticmethod
    def stock_out(
        db: Session,
        inventory_data
    ):

        product = (
            InventoryRepository.get_product_by_id(
                db,
                inventory_data.product_id
            )
        )

        if not product:
            raise ValueError(
                "Product not found"
            )

        if product.quantity < inventory_data.quantity:
            raise ValueError(
                "Insufficient stock"
            )

        new_quantity = (
            product.quantity
            - inventory_data.quantity
        )

        InventoryRepository.update_product_quantity(
            db,
            product,
            new_quantity
        )

        return InventoryRepository.create_inventory_log(
            db,
            inventory_data.product_id,
            inventory_data.quantity,
            "STOCK_OUT"
        )

    @staticmethod
    def inventory_history(
        db: Session
    ):

        return (
            InventoryRepository.get_inventory_history(
                db
            )
        )