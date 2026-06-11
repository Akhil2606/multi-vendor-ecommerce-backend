from fastapi import FastAPI

from app.routers.auth import router as auth_router
from app.routers.vendor import router as vendor_router
from app.routers.category import router as category_router
from app.routers.product import router as product_router
from app.routers.cart import router as cart_router
from app.routers.order import router as order_router
from app.routers.payment import router as payment_router
from app.routers.inventory import router as inventory_router
from app.routers.review import router as review_router
from app.routers.wishlist import router as wishlist_router
from app.routers.report import router as report_router
from app.routers.search import router as search_router

app = FastAPI(
    title="Multi Vendor E-Commerce Backend",
    version="1.0.0"
)

app.include_router(auth_router)
app.include_router(vendor_router)
app.include_router(category_router)
app.include_router(product_router)
app.include_router(cart_router)
app.include_router(order_router)
app.include_router(payment_router)
app.include_router(inventory_router)
app.include_router(review_router)
app.include_router(wishlist_router)
app.include_router(report_router)
app.include_router(search_router)


@app.get("/")
def home():
    return {
        "message": "Multi Vendor E-Commerce Backend Running Successfully"
    }