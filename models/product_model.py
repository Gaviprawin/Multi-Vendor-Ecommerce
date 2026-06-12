from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Float

from database import Base


class Product(Base):

    __tablename__ = "products"

    id = Column(
        Integer,
        primary_key=True
    )

    product_name = Column(
        String(200)
    )

    description = Column(
        String(1000)
    )

    category = Column(
        String(100)
    )

    price = Column(
        Float
    )

    quantity = Column(
        Integer
    )

    vendor_id = Column(
        Integer
    )

    status = Column(
        String(50),
        default="ACTIVE"
    )