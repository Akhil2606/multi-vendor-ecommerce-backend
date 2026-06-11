from pydantic import BaseModel, Field


class ProductCreate(BaseModel):
    product_name: str = Field(..., min_length=2, max_length=150)
    description: str = Field(..., min_length=5, max_length=500)
    category_id: int
    price: float
    quantity: int


class ProductUpdate(BaseModel):
    product_name: str = Field(..., min_length=2, max_length=150)
    description: str = Field(..., min_length=5, max_length=500)
    category_id: int
    price: float
    quantity: int
    status: bool


class ProductResponse(BaseModel):
    id: int
    product_name: str
    description: str
    category_id: int
    price: float
    quantity: int
    vendor_id: int
    status: bool

    class Config:
        from_attributes = True