from sqlalchemy import (
    Column,
    Integer,
    String,
    ForeignKey,
    Float,
    Boolean,
    DateTime
)
from sqlalchemy.orm import relationship
from datetime import datetime

from app.database import Base


class Product(Base):
    __tablename__ = "products"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    product_name = Column(
        String(150),
        nullable=False
    )

    description = Column(
        String(500),
        nullable=False
    )

    category_id = Column(
        Integer,
        ForeignKey("categories.id")
    )

    price = Column(
        Float,
        nullable=False
    )

    quantity = Column(
        Integer,
        nullable=False
    )

    vendor_id = Column(
        Integer,
        ForeignKey("vendors.id")
    )

    status = Column(
        Boolean,
        default=True
    )

    created_at = Column(
        DateTime,
        default=datetime.utcnow
    )

    updated_at = Column(
        DateTime,
        default=datetime.utcnow,
        onupdate=datetime.utcnow
    )

    category = relationship("Category")
    vendor = relationship("Vendor")