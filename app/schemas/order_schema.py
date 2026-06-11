from pydantic import BaseModel


class PlaceOrder(BaseModel):
    pass


class CancelOrder(BaseModel):
    order_id: int


class OrderResponse(BaseModel):
    id: int
    user_id: int
    status: str

    class Config:
        from_attributes = True


class OrderItemResponse(BaseModel):
    product_id: int
    quantity: int
    price: float

    class Config:
        from_attributes = True