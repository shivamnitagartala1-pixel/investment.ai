from __future__ import annotations

from decimal import Decimal

from sqlalchemy import CheckConstraint, Enum, ForeignKey, Index, Numeric, String, Text, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base, TimestampMixin, UUIDPrimaryKeyMixin
from app.models.enums import CompetitorRelationshipType, enum_values


class Competitor(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "competitors"
    __table_args__ = (
        UniqueConstraint("company_id", "competitor_company_id", name="uq_competitors_company_pair"),
        CheckConstraint("company_id <> competitor_company_id", name="ck_competitors_not_self"),
        CheckConstraint(
            "confidence_score IS NULL OR (confidence_score >= 0 AND confidence_score <= 1)",
            name="ck_competitors_confidence_range",
        ),
        Index("ix_competitors_company_relationship", "company_id", "relationship_type"),
    )

    company_id: Mapped[str] = mapped_column(ForeignKey("companies.id", ondelete="CASCADE"))
    competitor_company_id: Mapped[str] = mapped_column(ForeignKey("companies.id", ondelete="CASCADE"))
    relationship_type: Mapped[CompetitorRelationshipType] = mapped_column(
        Enum(
            CompetitorRelationshipType,
            name="competitor_relationship_type",
            values_callable=enum_values,
        ),
        nullable=False,
        default=CompetitorRelationshipType.PEER,
    )
    confidence_score: Mapped[Decimal | None] = mapped_column(Numeric(6, 5), nullable=True)
    source: Mapped[str | None] = mapped_column(String(128), nullable=True)
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)

    company: Mapped["Company"] = relationship(
        back_populates="competitor_links",
        foreign_keys=[company_id],
    )
    competitor_company: Mapped["Company"] = relationship(
        back_populates="competitor_backlinks",
        foreign_keys=[competitor_company_id],
    )
