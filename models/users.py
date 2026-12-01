from database import Base
from sqlalchemy import Column, String, Enum as sqlEnum, DateTime
from sqlalchemy.sql import func
from enum import Enum
import uuid
from sqlalchemy.dialects.postgresql import UUID


class UserRole(Enum):
    ADMIN = "admin"
    MANAGER = "manager"
    STAFF = "staff"

class User(Base):
    __tablename__ = "users"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email = Column(String, unique=True)
    name = Column(String, nullable=False)
    password = Column(String, nullable=False)
    role = Column(
        sqlEnum(UserRole, name="userrole"),
        default=UserRole.STAFF,
        nullable=False,
    )
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)
