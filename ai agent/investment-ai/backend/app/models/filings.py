from __future__ import annotations

from datetime import date, datetime
from typing import Any

from sqlalchemy import Enum, ForeignKey, Index, String, Text, UniqueConstraint
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base, TimestampMixin, UUIDPrimaryKeyMixin
from app.models.enums import DocumentProcessingStatus, FilingFormType, FiscalPeriod, enum_values


class AnnualReport(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "annual_reports"
    __table_args__ = (
        UniqueConstraint("company_id", "accession_number", name="uq_annual_reports_accession"),
        Index("ix_annual_reports_company_year", "company_id", "fiscal_year"),
        Index("ix_annual_reports_filed_at", "filed_at"),
    )

    company_id: Mapped[str] = mapped_column(ForeignKey("companies.id", ondelete="CASCADE"))
    fiscal_year: Mapped[int] = mapped_column(nullable=False)
    period_end_date: Mapped[date | None] = mapped_column(nullable=True)
    filed_at: Mapped[datetime | None] = mapped_column(nullable=True)
    form_type: Mapped[FilingFormType] = mapped_column(
        Enum(FilingFormType, name="filing_form_type", values_callable=enum_values),
        nullable=False,
        default=FilingFormType.FORM_10_K,
    )
    accession_number: Mapped[str | None] = mapped_column(String(64), nullable=True)
    title: Mapped[str | None] = mapped_column(String(512), nullable=True)
    source_url: Mapped[str | None] = mapped_column(String(2048), nullable=True)
    storage_uri: Mapped[str | None] = mapped_column(String(2048), nullable=True)
    text_checksum: Mapped[str | None] = mapped_column(String(128), nullable=True)
    processing_status: Mapped[DocumentProcessingStatus] = mapped_column(
        Enum(
            DocumentProcessingStatus,
            name="document_processing_status",
            values_callable=enum_values,
        ),
        nullable=False,
        default=DocumentProcessingStatus.PENDING,
    )
    source_metadata: Mapped[dict[str, Any] | None] = mapped_column(JSONB, nullable=True)

    company: Mapped["Company"] = relationship(back_populates="annual_reports")


class QuarterlyReport(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "quarterly_reports"
    __table_args__ = (
        UniqueConstraint("company_id", "accession_number", name="uq_quarterly_reports_accession"),
        Index("ix_quarterly_reports_company_period", "company_id", "fiscal_year", "fiscal_period"),
        Index("ix_quarterly_reports_filed_at", "filed_at"),
    )

    company_id: Mapped[str] = mapped_column(ForeignKey("companies.id", ondelete="CASCADE"))
    fiscal_year: Mapped[int] = mapped_column(nullable=False)
    fiscal_period: Mapped[FiscalPeriod] = mapped_column(
        Enum(FiscalPeriod, name="fiscal_period", values_callable=enum_values),
        nullable=False,
    )
    period_end_date: Mapped[date | None] = mapped_column(nullable=True)
    filed_at: Mapped[datetime | None] = mapped_column(nullable=True)
    form_type: Mapped[FilingFormType] = mapped_column(
        Enum(FilingFormType, name="filing_form_type", values_callable=enum_values),
        nullable=False,
        default=FilingFormType.FORM_10_Q,
    )
    accession_number: Mapped[str | None] = mapped_column(String(64), nullable=True)
    title: Mapped[str | None] = mapped_column(String(512), nullable=True)
    source_url: Mapped[str | None] = mapped_column(String(2048), nullable=True)
    storage_uri: Mapped[str | None] = mapped_column(String(2048), nullable=True)
    text_checksum: Mapped[str | None] = mapped_column(String(128), nullable=True)
    processing_status: Mapped[DocumentProcessingStatus] = mapped_column(
        Enum(
            DocumentProcessingStatus,
            name="document_processing_status",
            values_callable=enum_values,
        ),
        nullable=False,
        default=DocumentProcessingStatus.PENDING,
    )
    source_metadata: Mapped[dict[str, Any] | None] = mapped_column(JSONB, nullable=True)

    company: Mapped["Company"] = relationship(back_populates="quarterly_reports")


class EarningsCallTranscript(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "earnings_call_transcripts"
    __table_args__ = (
        UniqueConstraint(
            "company_id",
            "fiscal_year",
            "fiscal_period",
            "call_datetime",
            name="uq_earnings_call_transcripts_event",
        ),
        Index(
            "ix_earnings_call_transcripts_company_period",
            "company_id",
            "fiscal_year",
            "fiscal_period",
        ),
    )

    company_id: Mapped[str] = mapped_column(ForeignKey("companies.id", ondelete="CASCADE"))
    fiscal_year: Mapped[int | None] = mapped_column(nullable=True)
    fiscal_period: Mapped[FiscalPeriod | None] = mapped_column(
        Enum(FiscalPeriod, name="fiscal_period", values_callable=enum_values),
        nullable=True,
    )
    call_datetime: Mapped[datetime | None] = mapped_column(nullable=True)
    title: Mapped[str | None] = mapped_column(String(512), nullable=True)
    source_url: Mapped[str | None] = mapped_column(String(2048), nullable=True)
    storage_uri: Mapped[str | None] = mapped_column(String(2048), nullable=True)
    transcript_text: Mapped[str | None] = mapped_column(Text, nullable=True)
    text_checksum: Mapped[str | None] = mapped_column(String(128), nullable=True)
    processing_status: Mapped[DocumentProcessingStatus] = mapped_column(
        Enum(
            DocumentProcessingStatus,
            name="document_processing_status",
            values_callable=enum_values,
        ),
        nullable=False,
        default=DocumentProcessingStatus.PENDING,
    )
    source_metadata: Mapped[dict[str, Any] | None] = mapped_column(JSONB, nullable=True)

    company: Mapped["Company"] = relationship(back_populates="earnings_call_transcripts")
