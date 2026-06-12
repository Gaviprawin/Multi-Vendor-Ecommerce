from sqlalchemy import Column
from sqlalchemy import Integer

from database import Base


class Cart(Base):

    __tablename__ = "carts"

    id = Column(
        Integer,
        primary_key=True
    )

    customer_id = Column(
        Integer
    )