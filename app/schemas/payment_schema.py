from pydantic import BaseModel


class CreatePayment(BaseModel):
    order_id: int


class PaymentResponse(BaseModel):
    id: int
    order_id: int
    amount: float
    payment_status: str

    class Config:
        from_attributes = True