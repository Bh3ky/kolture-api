import enum
from sqlalchemy import String, Enum
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.models.base import Base

class UserRole(str, enum.Enum):
    tourist = "tourist"
    host = "host"
    admin = "admin"

class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    email: Mapped[str] = mapped_column(String, unique=True)
    hashed_password: Mapped[str]
    full_name: Mapped[str]
    role: Mapped[UserRole]

    host_profile = relationship("HostProfile", back_populates="user", uselist=False)