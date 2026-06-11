from sqlalchemy.orm import Session

from app.models.product import Product


class SearchRepository:

    @staticmethod
    def search_products(
        db: Session,
        search_data
    ):

        query = db.query(Product)

        if search_data.keyword:
            query = query.filter(
                Product.product_name.ilike(
                    f"%{search_data.keyword}%"
                )
            )

        if search_data.category_id:
            query = query.filter(
                Product.category_id
                == search_data.category_id
            )

        if search_data.vendor_id:
            query = query.filter(
                Product.vendor_id
                == search_data.vendor_id
            )

        if search_data.min_price is not None:
            query = query.filter(
                Product.price
                >= search_data.min_price
            )

        if search_data.max_price is not None:
            query = query.filter(
                Product.price
                <= search_data.max_price
            )

        if (
            search_data.sort_by == "price"
            and search_data.sort_order == "desc"
        ):
            query = query.order_by(
                Product.price.desc()
            )

        elif (
            search_data.sort_by == "price"
            and search_data.sort_order == "asc"
        ):
            query = query.order_by(
                Product.price.asc()
            )

        else:
            query = query.order_by(
                Product.id.asc()
            )

        offset = (
            search_data.page - 1
        ) * search_data.page_size

        return (
            query
            .offset(offset)
            .limit(search_data.page_size)
            .all()
        )