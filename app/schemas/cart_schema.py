from pydantic import BaseModel, Field


class AddToCart(BaseModel):
    product_id: int
    quantity: int = Field(..., gt=0)


class UpdateCartQuantity(BaseModel):
    product_id: int
    quantity: int = Field(..., gt=0)


class RemoveFromCart(BaseModel):
    product_id: int


class CartItemResponse(BaseModel):
    product_id: int
    quantity: int

    class Config:
        from_attributes = True