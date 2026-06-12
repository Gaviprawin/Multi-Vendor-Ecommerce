from sqlalchemy import Column
from sqlalchemy import Integer

from database import Base


class CartItem(Base):

    __tablename__ = "cart_items"

    id = Column(
        Integer,
        primary_key=True
    )

    cart_id = Column(
        Integer
    )

    product_id = Column(
        Integer
    )

    quantity = Column(
        Integer
    )