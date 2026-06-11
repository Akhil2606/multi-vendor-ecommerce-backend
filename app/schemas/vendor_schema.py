from pydantic import BaseModel, Field


class VendorCreate(BaseModel):
    business_name: str = Field(..., min_length=2, max_length=150)
    gst_number: str = Field(..., min_length=5, max_length=100)
    contact_number: str = Field(..., min_length=10, max_length=20)
    address: str = Field(..., min_length=5, max_length=500)


class VendorUpdate(BaseModel):
    business_name: str = Field(..., min_length=2, max_length=150)
    gst_number: str = Field(..., min_length=5, max_length=100)
    contact_number: str = Field(..., min_length=10, max_length=20)
    address: str = Field(..., min_length=5, max_length=500)
    status: bool


class VendorResponse(BaseModel):
    id: int
    user_id: int
    business_name: str
    gst_number: str
    contact_number: str
    address: str
    status: bool

    class Config:
        from_attributes = True