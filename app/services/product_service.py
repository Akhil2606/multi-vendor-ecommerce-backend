from sqlalchemy.orm import Session

from app.repository.product_repository import ProductRepository
from app.repository.vendor_repository import VendorRepository
from app.services.audit_service import AuditService


class ProductService:

    @staticmethod
    def create_product(
        db: Session,
        user_id: int,
        product_data
    ):

        vendor = VendorRepository.get_vendor_by_user_id(
            db,
            user_id
        )

        if not vendor:
            raise ValueError(
                "Vendor profile not found"
            )

        product_dict = product_data.model_dump()

        product_dict["vendor_id"] = vendor.id

        product = ProductRepository.create_product(
            db,
            product_dict
        )

        AuditService.create_log(
            db=db,
            user_id=user_id,
            action="PRODUCT_CREATE",
            description=f"Product {product.product_name} created"
        )

        return {
            "id": product.id,
            "product_name": product.product_name,
            "description": product.description,
            "category_id": product.category_id,
            "vendor_id": product.vendor_id,
            "price": product.price,
            "quantity": product.quantity
        }

    @staticmethod
    def get_product_by_id(
        db: Session,
        product_id: int
    ):

        product = (
            ProductRepository.get_product_by_id(
                db,
                product_id
            )
        )

        if not product:
            raise ValueError(
                "Product not found"
            )

        return product

    @staticmethod
    def get_all_products(
        db: Session
    ):

        return ProductRepository.get_all_products(
            db
        )

    @staticmethod
    def update_product(
        db: Session,
        product_id: int,
        product_data
    ):

        product = (
            ProductRepository.get_product_by_id(
                db,
                product_id
            )
        )

        if not product:
            raise ValueError(
                "Product not found"
            )

        updated_product = ProductRepository.update_product(
            db,
            product,
            product_data.model_dump()
        )

        AuditService.create_log(
            db=db,
            user_id=updated_product.vendor_id,
            action="PRODUCT_UPDATE",
            description=f"Product {updated_product.product_name} updated"
        )

        return {
            "id": updated_product.id,
            "product_name": updated_product.product_name,
            "description": updated_product.description,
            "category_id": updated_product.category_id,
            "vendor_id": updated_product.vendor_id,
            "price": updated_product.price,
            "quantity": updated_product.quantity
        }

    @staticmethod
    def delete_product(
        db: Session,
        product_id: int
    ):

        product = (
            ProductRepository.get_product_by_id(
                db,
                product_id
            )
        )

        if not product:
            raise ValueError(
                "Product not found"
            )

        AuditService.create_log(
            db=db,
            user_id=product.vendor_id,
            action="PRODUCT_DELETE",
            description=f"Product {product.product_name} deleted"
        )

        ProductRepository.delete_product(
            db,
            product
        )

        return {
            "message": "Product deleted successfully"
        }