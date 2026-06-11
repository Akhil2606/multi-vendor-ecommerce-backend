from pydantic import BaseModel, Field


class AddReview(BaseModel):
    product_id: int
    rating: int = Field(..., ge=1, le=5)
    review: str | None = None


class UpdateReview(BaseModel):
    rating: int = Field(..., ge=1, le=5)
    review: str | None = None


class ReviewResponse(BaseModel):
    id: int
    user_id: int
    product_id: int
    rating: int
    review: str | None

    class Config:
        from_attributes = True