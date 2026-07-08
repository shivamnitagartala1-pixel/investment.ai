from __future__ import annotations

from datetime import datetime
from decimal import Decimal
from typing import Any

from sqlalchemy import CheckConstraint, Enum, ForeignKey, Index, Numeric, String, Text
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base, TimestampMixin, UUIDPrimaryKeyMixin
from app.models.enums import AIAnalysisStatus, AIAnalysisType, enum_values


class AIAnalysisHistory(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "ai_analysis_history"
    __table_args__ = (
        CheckConstraint(
            "cost_usd IS NULL OR cost_usd >= 0",
            name="ck_ai_analysis_history_cost_non_negative",
        ),
        Index("ix_ai_analysis_history_company_type_created", "company_id", "analysis_type", "created_at"),
        Index("ix_ai_analysis_history_user_created", "user_id", "created_at"),
        Index("ix_ai_analysis_history_status", "status"),
    )

    company_id: Mapped[str | None] = mapped_column(
        ForeignKey("companies.id", ondelete="CASCADE"),
        nullable=True,
    )
    user_id: Mapped[str | None] = mapped_column(ForeignKey("users.id", ondelete="SET NULL"))
    report_id: Mapped[str | None] = mapped_column(
        ForeignKey("investment_reports.id", ondelete="SET NULL"),
        nullable=True,
    )
    analysis_type: Mapped[AIAnalysisType] = mapped_column(
        Enum(AIAnalysisType, name="ai_analysis_type", values_callable=enum_values),
        nullable=False,
    )
    status: Mapped[AIAnalysisStatus] = mapped_column(
        Enum(AIAnalysisStatus, name="ai_analysis_status", values_callable=enum_values),
        nullable=False,
        default=AIAnalysisStatus.QUEUED,
    )
    model_name: Mapped[str | None] = mapped_column(String(128), nullable=True)
    prompt_version: Mapped[str | None] = mapped_column(String(64), nullable=True)
    correlation_id: Mapped[str | None] = mapped_column(String(128), nullable=True, index=True)
    input_payload: Mapped[dict[str, Any] | None] = mapped_column(JSONB, nullable=True)
    output_payload: Mapped[dict[str, Any] | None] = mapped_column(JSONB, nullable=True)
    token_usage: Mapped[dict[str, Any] | None] = mapped_column(JSONB, nullable=True)
    cost_usd: Mapped[Decimal | None] = mapped_column(Numeric(18, 8), nullable=True)
    started_at: Mapped[datetime | None] = mapped_column(nullable=True)
    completed_at: Mapped[datetime | None] = mapped_column(nullable=True)
    error_message: Mapped[str | None] = mapped_column(Text, nullable=True)

    company: Mapped["Company | None"] = relationship(back_populates="ai_analysis_history")
    user: Mapped["User | None"] = relationship(back_populates="ai_analysis_history")
    report: Mapped["InvestmentReport | None"] = relationship(back_populates="ai_analysis_history")
