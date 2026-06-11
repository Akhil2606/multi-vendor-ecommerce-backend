from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.dependencies import get_db
from app.schemas.search_schema import ProductSearch
from app.services.search_service import SearchService

router = APIRouter(
    prefix="/search",
    tags=["Search & Filters"]
)


@router.post("/products")
def search_products(
    search: ProductSearch,
    db: Session = Depends(get_db)
):

    return SearchService.search_products(
        db,
        search
    )