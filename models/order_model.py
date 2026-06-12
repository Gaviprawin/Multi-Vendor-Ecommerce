from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Float
from sqlalchemy import DateTime

from datetime import datetime

from database import Base


class Order(Base):

    __tablename__ = "orders"

    id = Column(
        Integer,
        primary_key=True
    )

    customer_id = Column(
        Integer
    )

    total_amount = Column(
        Float
    )

    status = Column(
        String(50),
        default="PENDING"
    )

    created_at = Column(
        DateTime,
        default=datetime.now
    )