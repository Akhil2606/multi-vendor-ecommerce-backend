from sqlalchemy.orm import Session

from app.repository.vendor_repository import VendorRepository


class VendorService:

    @staticmethod
    def create_vendor_profile(
        db: Session,
        user_id: int,
        vendor_data
    ):

        existing_vendor = (
            VendorRepository.get_vendor_by_user_id(
                db,
                user_id
            )
        )

        if existing_vendor:
            raise ValueError(
                "Vendor profile already exists"
            )

        vendor_dict = vendor_data.model_dump()

        vendor_dict["user_id"] = user_id

        return VendorRepository.create_vendor(
            db,
            vendor_dict
        )

    @staticmethod
    def get_vendor_profile(
        db: Session,
        user_id: int
    ):

        vendor = (
            VendorRepository.get_vendor_by_user_id(
                db,
                user_id
            )
        )

        if not vendor:
            raise ValueError(
                "Vendor profile not found"
            )

        return vendor

    @staticmethod
    def update_vendor_profile(
        db: Session,
        user_id: int,
        vendor_data
    ):

        vendor = (
            VendorRepository.get_vendor_by_user_id(
                db,
                user_id
            )
        )

        if not vendor:
            raise ValueError(
                "Vendor profile not found"
            )

        return VendorRepository.update_vendor(
            db,
            vendor,
            vendor_data.model_dump()
        )
    
    @staticmethod
    def vendor_dashboard(
        db: Session,
        user_id: int
    ):

        vendor = (
            VendorRepository.get_vendor_by_user_id(
                db,
                user_id
            )
        )

        if not vendor:
            raise ValueError(
                "Vendor profile not found"
            )

        return {
            "vendor_id": vendor.id,
            "business_name": vendor.business_name,
            "total_products": 0,
            "total_orders": 0,
            "revenue_generated": 0
        }