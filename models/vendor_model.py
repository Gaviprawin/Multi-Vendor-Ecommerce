from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String

from database import Base


class Vendor(Base):

    __tablename__ = "vendors"

    id = Column(
        Integer,
        primary_key=True
    )

    user_id = Column(
        Integer
    )

    business_name = Column(
        String(200)
    )

    gst_number = Column(
        String(100)
    )

    contact_number = Column(
        String(50)
    )

    address = Column(
        String(500)
    )

    status = Column(
        String(50),
        default="PENDING"
    )