from sqlalchemy import String, Boolean, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.models.base import Base

class HostProfile(Base):
    __tablename__ = "host_profiles"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    display_name: Mapped[str]
    community: Mapped[str]
    languages: Mapped[str]
    bio_story: Mapped[str]
    verified: Mapped[bool] = mapped_column(Boolean, default=False)

    user = relationship("User", back_populates="host_profile")