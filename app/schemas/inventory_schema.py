from pydantic import BaseModel, Field


class StockIn(BaseModel):
    product_id: int
    quantity: int = Field(..., gt=0)


class StockOut(BaseModel):
    product_id: int
    quantity: int = Field(..., gt=0)


class InventoryResponse(BaseModel):
    id: int
    product_id: int
    quantity: int
    action: str

    class Config:
        from_attributes = True