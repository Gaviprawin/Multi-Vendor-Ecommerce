from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String

from database import Base


class InventoryLog(Base):

    __tablename__ = "inventory_logs"

    id = Column(
        Integer,
        primary_key=True
    )

    product_id = Column(
        Integer
    )

    action = Column(
        String(50)
    )

    quantity = Column(
        Integer
    )