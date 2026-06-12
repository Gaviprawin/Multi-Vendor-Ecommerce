from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String

from database import Base


class AuditLog(Base):

    __tablename__ = "audit_logs"

    id = Column(
        Integer,
        primary_key=True
    )

    user_id = Column(
        Integer
    )

    action = Column(
        String(100)
    )

    module = Column(
        String(100)
    )