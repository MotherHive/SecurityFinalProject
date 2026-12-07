from datetime import datetime, timezone
from sqlalchemy import String, Boolean, DateTime, CheckConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship, validates
from models.base import Base

class Order(Base):
    __tablename__ = "orders"

    NEXT_STATUS = {
        "pending": "processing",
        "processing": "shipped",
        "shipped": "delivered",
        "delivered": "finished",
        "finished": None,
    }

    id: Mapped[int] = mapped_column(primary_key=True)
    status: Mapped[str] = mapped_column(String(20), nullable=False, default="pending")
    approved: Mapped[bool] = mapped_column(Boolean, nullable=False, default=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, nullable=False, default=lambda: datetime.now(timezone.utc))

    items: Mapped[list["OrderItem"]] = relationship(
        back_populates="order",
        cascade="all, delete-orphan",
    )

    __table_args__ = (
        CheckConstraint(
            "status IN ('pending', 'processing', 'shipped', 'delivered', 'finished')",
            name="check_order_status"
        ),
        CheckConstraint("NOT approved OR status = 'finished'", name="check_approved_only_when_finished")
    )

    @property
    def next_status(self) -> str | None:
        return self.NEXT_STATUS.get(self.status)

    @validates("status")
    def validate_status(self, key, new_status):
        if self.status is None:
            if new_status != "pending":
                raise ValueError("New orders must start as 'pending'.")
            return new_status

        if new_status == self.status:
            return new_status

        if self.approved:
            raise ValueError("Approved orders cannot change status.")

        expected_next = self.NEXT_STATUS.get(self.status)
        if new_status != expected_next:
            raise ValueError(
                f"Invalid status transition from '{self.status}' to '{new_status}'. "
                f"Expected '{expected_next}'."
            )

        return new_status

    @validates("approved")
    def validate_approved(self, key, new_approved):
        if self.approved is None:
            if new_approved:
                raise ValueError("New orders cannot start as approved.")
            return new_approved

        if new_approved and self.status != "finished":
            raise ValueError("Order must be 'finished' before a manager can approve it.")

        if not new_approved and self.approved:
            raise ValueError("Approved orders cannot be unapproved.")

        return new_approved