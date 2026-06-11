from sqlalchemy.orm import Session

from app.models.vendor import Vendor


class VendorRepository:

    @staticmethod
    def get_vendor_by_user_id(
        db: Session,
        user_id: int
    ):
        return (
            db.query(Vendor)
            .filter(Vendor.user_id == user_id)
            .first()
        )

    @staticmethod
    def create_vendor(
        db: Session,
        vendor_data: dict
    ):

        vendor = Vendor(**vendor_data)

        db.add(vendor)
        db.commit()
        db.refresh(vendor)

        return vendor

    @staticmethod
    def update_vendor(
        db: Session,
        vendor: Vendor,
        vendor_data: dict
    ):

        for key, value in vendor_data.items():
            setattr(vendor, key, value)

        db.commit()
        db.refresh(vendor)

        return vendor
    
    @staticmethod
    def get_vendor_by_id(
        db: Session,
        vendor_id: int
    ):
        return (
            db.query(Vendor)
            .filter(Vendor.id == vendor_id)
            .first()
        )