from __future__ import annotations

from datetime import datetime
from decimal import Decimal
from typing import Any

from sqlalchemy import CheckConstraint, Enum, ForeignKey, Index, Numeric, String, Text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base, SoftDeleteMixin, TimestampMixin, UUIDPrimaryKeyMixin
from app.models.enums import InvestmentRecommendation, ReportStatus, enum_values


class InvestmentReport(UUIDPrimaryKeyMixin, TimestampMixin, SoftDeleteMixin, Base):
    __tablename__ = "investment_reports"
    __table_args__ = (
        CheckConstraint(
            "confidence_score IS NULL OR (confidence_score >= 0 AND confidence_score <= 1)",
            name="ck_investment_reports_confidence_range",
        ),
        Index("ix_investment_reports_company_report_date", "company_id", "report_date"),
        Index("ix_investment_reports_user_created_at", "user_id", "created_at"),
        Index("ix_investment_reports_status", "status"),
    )

    company_id: Mapped[str] = mapped_column(ForeignKey("companies.id", ondelete="CASCADE"))
    user_id: Mapped[str | None] = mapped_column(ForeignKey("users.id", ondelete="SET NULL"))
    valuation_result_id: Mapped[str | None] = mapped_column(
        ForeignKey("valuation_results.id", ondelete="SET NULL"),
        nullable=True,
    )
    title: Mapped[str] = mapped_column(String(512), nullable=False)
    recommendation: Mapped[InvestmentRecommendation | None] = mapped_column(
        Enum(
            InvestmentRecommendation,
            name="investment_recommendation",
            values_callable=enum_values,
        ),
        nullable=True,
    )
    confidence_score: Mapped[Decimal | None] = mapped_column(Numeric(6, 5), nullable=True)
    status: Mapped[ReportStatus] = mapped_column(
        Enum(ReportStatus, name="report_status", values_callable=enum_values),
        nullable=False,
        default=ReportStatus.DRAFT,
    )
    report_date: Mapped[datetime | None] = mapped_column(nullable=True)
    summary: Mapped[str | None] = mapped_column(Text, nullable=True)
    report_markdown: Mapped[str | None] = mapped_column(Text, nullable=True)
    storage_uri: Mapped[str | None] = mapped_column(String(2048), nullable=True)
    risks: Mapped[list[dict[str, Any]] | None] = mapped_column(JSONB, nullable=True)
    opportunities: Mapped[list[dict[str, Any]] | None] = mapped_column(JSONB, nullable=True)
    source_snapshot: Mapped[dict[str, Any] | None] = mapped_column(JSONB, nullable=True)

    company: Mapped["Company"] = relationship(back_populates="investment_reports")
    user: Mapped["User | None"] = relationship(back_populates="investment_reports")
    valuation_result: Mapped["ValuationResult | None"] = relationship(
        back_populates="investment_reports"
    )
    ai_analysis_history: Mapped[list["AIAnalysisHistory"]] = relationship(back_populates="report")
