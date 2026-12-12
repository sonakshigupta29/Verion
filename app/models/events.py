from datetime import datetime
from sqlalchemy import String, DateTime, func, ForeignKey, Integer, Text, CheckConstraint
from sqlalchemy.orm import Mapped, mapped_column
from app.models.base import Base

class Event(Base):
    __tablename__ = "events"

    __table_args__ = (
        CheckConstraint("seat_limit > 0", name="ck_events_seat_limit_positive"),
    )

    id: Mapped[int] = mapped_column(primary_key=True)

    title: Mapped[str] = mapped_column(String(100), nullable=False)

    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    
    organizer_id: Mapped[int] =  mapped_column(
        ForeignKey("users.id"), nullable=False, index=True
)
    seat_limit: Mapped[int] = mapped_column(Integer, nullable=False)
    starts_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())