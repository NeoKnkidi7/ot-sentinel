
from datetime import datetime, timezone

from sqlalchemy import (
    Boolean,
    CheckConstraint,
    DateTime,
    Index,
    Integer,
    String,
    func,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base


def utc_now() -> datetime:
    """Return the current timezone-aware UTC timestamp."""
    return datetime.now(timezone.utc)


class Asset(Base):
    """Represents an industrial device in the OT network inventory."""

    __tablename__ = "assets"

    __table_args__ = (
        CheckConstraint(
            "criticality IN ('LOW', 'MEDIUM', 'HIGH', 'CRITICAL')",
            name="ck_assets_criticality",
        ),
        CheckConstraint(
            "status IN ('ACTIVE', 'INACTIVE', 'UNKNOWN')",
            name="ck_assets_status",
        ),
        Index("ix_assets_ip_address", "ip_address"),
        Index("ix_assets_device_type", "device_type"),
        Index("ix_assets_network_zone", "network_zone"),
        Index("ix_assets_status", "status"),
    )

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
    )

    asset_tag: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        nullable=False,
    )

    hostname: Mapped[str] = mapped_column(
        String(100),
        nullable=False,
    )

    ip_address: Mapped[str] = mapped_column(
        String(45),
        nullable=False,
    )

    mac_address: Mapped[str | None] = mapped_column(
        String(17),
        nullable=True,
    )

    device_type: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
    )

    manufacturer: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    model: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    operating_system: Mapped[str | None] = mapped_column(
        String(100),
        nullable=True,
    )

    network_zone: Mapped[str] = mapped_column(
        String(50),
        nullable=False,
    )

    criticality: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        default="MEDIUM",
    )

    status: Mapped[str] = mapped_column(
        String(20),
        nullable=False,
        default="UNKNOWN",
    )

    is_authorized: Mapped[bool] = mapped_column(
        Boolean,
        nullable=False,
        default=True,
    )

    first_seen: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        default=utc_now,
    )

    last_seen: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
    )

    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        nullable=False,
        server_default=func.now(),
        onupdate=func.now(),
    )

    # One asset can be the source of many network events.
    outgoing_events: Mapped[list["NetworkEvent"]] = relationship(
        back_populates="source_asset",
        foreign_keys="NetworkEvent.source_asset_id",
    )

    # One asset can be the destination of many network events.
    incoming_events: Mapped[list["NetworkEvent"]] = relationship(
        back_populates="destination_asset",
        foreign_keys="NetworkEvent.destination_asset_id",
    )

    def __repr__(self) -> str:
        return (
            f"Asset(id={self.id}, "
            f"asset_tag='{self.asset_tag}', "
            f"hostname='{self.hostname}')"
        )
