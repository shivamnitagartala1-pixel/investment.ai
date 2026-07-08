from __future__ import annotations

from datetime import date
from decimal import Decimal
from typing import Any

from sqlalchemy import CheckConstraint, Enum, ForeignKey, Index, Numeric, String
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base, TimestampMixin, UUIDPrimaryKeyMixin
from app.models.enums import ValuationMethod, enum_values


class ValuationResult(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "valuation_results"
    __table_args__ = (
        CheckConstraint(
            "confidence_score IS NULL OR (confidence_score >= 0 AND confidence_score <= 1)",
            name="ck_valuation_results_confidence_range",
        ),
        Index("ix_valuation_results_company_date", "company_id", "valuation_date"),
        Index("ix_valuation_results_company_method", "company_id", "valuation_method"),
    )

    company_id: Mapped[str] = mapped_column(ForeignKey("companies.id", ondelete="CASCADE"))
    created_by_user_id: Mapped[str | None] = mapped_column(
        ForeignKey("users.id", ondelete="SET NULL"),
        nullable=True,
    )
    valuation_date: Mapped[date] = mapped_column(nullable=False)
    valuation_method: Mapped[ValuationMethod] = mapped_column(
        Enum(ValuationMethod, name="valuation_method", values_callable=enum_values),
        nullable=False,
    )
    currency_code: Mapped[str] = mapped_column(String(3), nullable=False, default="USD")
    intrinsic_value: Mapped[Decimal | None] = mapped_column(Numeric(18, 6), nullable=True)
    current_price: Mapped[Decimal | None] = mapped_column(Numeric(18, 6), nullable=True)
    upside_downside_pct: Mapped[Decimal | None] = mapped_column(Numeric(10, 6), nullable=True)
    margin_of_safety_pct: Mapped[Decimal | None] = mapped_column(Numeric(10, 6), nullable=True)
    discount_rate: Mapped[Decimal | None] = mapped_column(Numeric(10, 6), nullable=True)
    terminal_growth_rate: Mapped[Decimal | None] = mapped_column(Numeric(10, 6), nullable=True)
    confidence_score: Mapped[Decimal | None] = mapped_column(Numeric(6, 5), nullable=True)
    assumptions: Mapped[dict[str, Any] | None] = mapped_column(JSONB, nullable=True)
    peer_snapshot: Mapped[dict[str, Any] | None] = mapped_column(JSONB, nullable=True)

    company: Mapped["Company"] = relationship(back_populates="valuation_results")
    created_by: Mapped["User | None"] = relationship(back_populates="valuation_results")
    investment_reports: Mapped[list["InvestmentReport"]] = relationship(back_populates="valuation_result")
