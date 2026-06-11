from sqlalchemy.orm import Session
from sqlalchemy import func

from app.models.user import User
from app.models.vendor import Vendor
from app.models.product import Product
from app.models.order import Order
from app.models.payment import Payment


class ReportRepository:

    @staticmethod
    def admin_dashboard(
        db: Session
    ):

        total_users = db.query(User).count()

        total_vendors = db.query(Vendor).count()

        total_products = db.query(Product).count()

        total_orders = db.query(Order).count()

        total_revenue = (
            db.query(
                func.coalesce(
                    func.sum(Payment.amount),
                    0
                )
            ).scalar()
        )

        return {
            "total_users": total_users,
            "total_vendors": total_vendors,
            "total_products": total_products,
            "total_orders": total_orders,
            "total_revenue": float(
                total_revenue
            )
        }

    @staticmethod
    def vendor_dashboard(
        db: Session,
        vendor_id: int
    ):

        total_products = (
            db.query(Product)
            .filter(
                Product.vendor_id == vendor_id
            )
            .count()
        )

        # Will improve later
        total_orders = 0

        revenue_generated = 0.0

        return {
            "total_products": total_products,
            "total_orders": total_orders,
            "revenue_generated": revenue_generated
        }