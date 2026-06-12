from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import Float
from sqlalchemy import String
from sqlalchemy import DateTime

from datetime import datetime

from database import Base


class Payment(Base):

    __tablename__ = "payments"

    id = Column(
        Integer,
        primary_key=True
    )

    order_id = Column(
        Integer
    )

    amount = Column(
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