from sqlalchemy.orm import Session

from app.repository.search_repository import (
    SearchRepository
)


class SearchService:

    @staticmethod
    def search_products(
        db: Session,
        search_data
    ):

        return (
            SearchRepository.search_products(
                db,
                search_data
            )
        )