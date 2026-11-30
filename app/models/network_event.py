
from datetime import datetime, timezone

from sqlalchemy import (
    CheckConstraint,
    DateTime,
    ForeignKey,
    Index,
    Integer,
    JSON,
    String,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base


def utc_now() -> datetime:
    """Return the current timezone-aware UTC timestamp."""
    return datetime.now(timezone.utc)


class NetworkEvent(Base):
    """Represents a network communication event."""

    __tablename__ = "network_events"

    __table_args__ = (
        CheckConstraint(
            "source_port IS NULL OR "
            "(source_port >= 0 AND source_port <= 65535)",
            name="ck_network_events_source_port",
        ),
        CheckConstraint(
            "destination_port IS NULL OR "
            "(destination_port >= 0 AND destination_port <= 65535)",
            name="ck_network_events_destination_port",
        ),
        CheckConstraint(
            "packet_size IS NULL OR packet_size >= 0",
            name="ck_network_events_packet_size",
        ),
        Index("ix_network_events_timestamp", "timestamp"),
        Index("ix_network_events_source_ip", "source_ip"),
        Index("ix_network_events_destination_ip", "destination_ip"),
        Index("ix_network_events_application_protocol", "application_protocol"),
    )

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
    )

    source_asset_id: Mapped[int | None] = mapped_column(
        Integer,
        ForeignKey("assets.id", ondelete="SET NULL"),
        nullable=True,
    )

    destination_asset_id: Mapped[int | None] = mapped_column(
        Integer,
        ForeignKey("assets.id", ondelete="SET NULL"),
        nullable=True,
    )

    source_ip: Mapped[str] = mapped_column(
        String(45),
        nullable=False,
    )

    destination_ip: Mapped[str] = mapped_column(
        String(45),
        nullable=False,
    )

    source_port: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True,
    )

    destination_port: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True,
    )

    transport_protocol: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
    )

    application_protocol: Mapped[str | None] = mapped_column(
        String(50),
        nullable=True,
    )

    event_type: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
        default="COMMUNICATION",
    )

    packet_size: Mapped[int | None] = mapped_column(
        Integer,
        nullable=True,
    )

    timestamp: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=utc_now,
    )

    capture_source: Mapped[str] = mapped_column(
        String(30),
        nullable=False,
        default="SYNTHETIC",
    )

    event_metadata: Mapped[dict | None] = mapped_column(
        "metadata",
        JSON,
        nullable=True,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )

    source_asset: Mapped["Asset | None"] = relationship(
        back_populates="outgoing_events",
        foreign_keys=[source_asset_id],
    )

    destination_asset: Mapped["Asset | None"] = relationship(
        back_populates="incoming_events",
        foreign_keys=[destination_asset_id],
    )

    def __repr__(self) -> str:
        return (
            f"NetworkEvent(id={self.id}, "
            f"source='{self.source_ip}', "
            f"destination='{self.destination_ip}', "
            f"protocol='{self.transport_protocol}')"
        )
