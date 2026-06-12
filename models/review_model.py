from sqlalchemy import Column, Integer, String, Float

from database import Base


class Review(Base):

    __tablename__ = "reviews"

    id = Column(Integer, primary_key=True)

    product_id = Column(Integer)

    customer_id = Column(Integer)

    rating = Column(Float)

    comment = Column(String(500))