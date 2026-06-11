from pydantic import BaseModel


class ProductSearch(BaseModel):
    keyword: str | None = None
    category_id: int | None = None
    vendor_id: int | None = None
    min_price: float | None = None
    max_price: float | None = None
    page: int = 1
    page_size: int = 10
    sort_by: str = "id"
    sort_order: str = "asc"