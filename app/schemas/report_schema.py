from pydantic import BaseModel


class AdminDashboardResponse(BaseModel):
    total_users: int
    total_vendors: int
    total_products: int
    total_orders: int
    total_revenue: float


class VendorDashboardResponse(BaseModel):
    total_products: int
    total_orders: int
    revenue_generated: float