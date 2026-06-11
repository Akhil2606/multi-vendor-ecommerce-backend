from pydantic import BaseModel


class AddWishlist(BaseModel):
    product_id: int


class RemoveWishlist(BaseModel):
    product_id: int


class WishlistResponse(BaseModel):
    id: int
    user_id: int
    product_id: int

    class Config:
        from_attributes = True