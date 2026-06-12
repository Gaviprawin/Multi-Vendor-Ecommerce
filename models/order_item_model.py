from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import Float

from database import Base


class OrderItem(Base):

    __tablename__ = "order_items"

    id = Column(
        Integer,
        primary_key=True
    )

    order_id = Column(
        Integer
    )

    product_id = Column(
        Integer
    )

    quantity = Column(
        Integer
    )

    price = Column(
        Float
    )