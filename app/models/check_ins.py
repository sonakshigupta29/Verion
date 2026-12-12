
from datetime import datetime

from sqlalchemy import (
    String, DateTime, ForeignKey,
    CheckConstraint, func
)
from sqlalchemy.orm import Mapped, mapped_column

from app.models.base import Base


class CheckIn(Base):
    __tablename__ = "check_ins"

    __table_args__ = (
        CheckConstraint(
            "method IN ('qr', 'manual')",
            name="ck_check_ins_method"
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)

    registration_id: Mapped[int] = mapped_column(
        ForeignKey("registrations.id"),
        unique=True,
        nullable=False
    )

    verified_by: Mapped[int] = mapped_column(
        ForeignKey("users.id"), nullable=False, index=True
    )

    checked_in_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), server_default=func.now()
    )

    method: Mapped[str] = mapped_column(
        String(20), default="qr", nullable=False
    )
