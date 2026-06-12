from sqlalchemy import Column, Integer

from database import Base


class Wishlist(Base):

    __tablename__ = "wishlists"

    id = Column(Integer, primary_key=True)

    customer_id = Column(Integer)

    product_id = Column(Integer)