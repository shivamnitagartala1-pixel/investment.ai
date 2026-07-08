from __future__ import annotations

from datetime import date
from decimal import Decimal

from sqlalchemy import CheckConstraint, Enum, ForeignKey, Index, Numeric, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base, TimestampMixin, UUIDPrimaryKeyMixin
from app.models.enums import DataProvider, FiscalPeriod, enum_values


class FinancialStatement(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "financial_statements"
    __table_args__ = (
        UniqueConstraint(
            "company_id",
            "fiscal_year",
            "fiscal_period",
            name="uq_financial_statements_company_period",
        ),
        CheckConstraint("fiscal_year >= 1900", name="ck_financial_statements_fiscal_year"),
        Index("ix_financial_statements_company_year", "company_id", "fiscal_year"),
    )

    company_id: Mapped[str] = mapped_column(ForeignKey("companies.id", ondelete="CASCADE"))
    fiscal_year: Mapped[int] = mapped_column(nullable=False)
    fiscal_period: Mapped[FiscalPeriod] = mapped_column(
        Enum(FiscalPeriod, name="fiscal_period", values_callable=enum_values),
        nullable=False,
    )
    period_start_date: Mapped[date | None] = mapped_column(nullable=True)
    period_end_date: Mapped[date] = mapped_column(nullable=False)
    filing_date: Mapped[date | None] = mapped_column(nullable=True)
    currency_code: Mapped[str] = mapped_column(String(3), nullable=False, default="USD")
    revenue: Mapped[Decimal | None] = mapped_column(Numeric(24, 4), nullable=True)
    gross_profit: Mapped[Decimal | None] = mapped_column(Numeric(24, 4), nullable=True)
    operating_income: Mapped[Decimal | None] = mapped_column(Numeric(24, 4), nullable=True)
    net_income: Mapped[Decimal | None] = mapped_column(Numeric(24, 4), nullable=True)
    eps_basic: Mapped[Decimal | None] = mapped_column(Numeric(18, 6), nullable=True)
    eps_diluted: Mapped[Decimal | None] = mapped_column(Numeric(18, 6), nullable=True)
    ebitda: Mapped[Decimal | None] = mapped_column(Numeric(24, 4), nullable=True)
    shares_basic: Mapped[Decimal | None] = mapped_column(Numeric(24, 4), nullable=True)
    shares_diluted: Mapped[Decimal | None] = mapped_column(Numeric(24, 4), nullable=True)
    gross_margin: Mapped[Decimal | None] = mapped_column(Numeric(10, 6), nullable=True)
    operating_margin: Mapped[Decimal | None] = mapped_column(Numeric(10, 6), nullable=True)
    roe: Mapped[Decimal | None] = mapped_column(Numeric(10, 6), nullable=True)
    roce: Mapped[Decimal | None] = mapped_column(Numeric(10, 6), nullable=True)
    source_provider: Mapped[DataProvider] = mapped_column(
        Enum(DataProvider, name="data_provider", values_callable=enum_values),
        nullable=False,
        default=DataProvider.OTHER,
    )
    source_url: Mapped[str | None] = mapped_column(String(2048), nullable=True)

    company: Mapped["Company"] = relationship(back_populates="financial_statements")


class BalanceSheet(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "balance_sheets"
    __table_args__ = (
        UniqueConstraint("company_id", "fiscal_year", "fiscal_period", name="uq_balance_sheets_period"),
        CheckConstraint("fiscal_year >= 1900", name="ck_balance_sheets_fiscal_year"),
        Index("ix_balance_sheets_company_year", "company_id", "fiscal_year"),
    )

    company_id: Mapped[str] = mapped_column(ForeignKey("companies.id", ondelete="CASCADE"))
    fiscal_year: Mapped[int] = mapped_column(nullable=False)
    fiscal_period: Mapped[FiscalPeriod] = mapped_column(
        Enum(FiscalPeriod, name="fiscal_period", values_callable=enum_values),
        nullable=False,
    )
    period_end_date: Mapped[date] = mapped_column(nullable=False)
    filing_date: Mapped[date | None] = mapped_column(nullable=True)
    currency_code: Mapped[str] = mapped_column(String(3), nullable=False, default="USD")
    total_assets: Mapped[Decimal | None] = mapped_column(Numeric(24, 4), nullable=True)
    total_liabilities: Mapped[Decimal | None] = mapped_column(Numeric(24, 4), nullable=True)
    total_equity: Mapped[Decimal | None] = mapped_column(Numeric(24, 4), nullable=True)
    cash_and_equivalents: Mapped[Decimal | None] = mapped_column(Numeric(24, 4), nullable=True)
    short_term_debt: Mapped[Decimal | None] = mapped_column(Numeric(24, 4), nullable=True)
    long_term_debt: Mapped[Decimal | None] = mapped_column(Numeric(24, 4), nullable=True)
    total_debt: Mapped[Decimal | None] = mapped_column(Numeric(24, 4), nullable=True)
    current_assets: Mapped[Decimal | None] = mapped_column(Numeric(24, 4), nullable=True)
    current_liabilities: Mapped[Decimal | None] = mapped_column(Numeric(24, 4), nullable=True)
    current_ratio: Mapped[Decimal | None] = mapped_column(Numeric(12, 6), nullable=True)
    inventory: Mapped[Decimal | None] = mapped_column(Numeric(24, 4), nullable=True)
    receivables: Mapped[Decimal | None] = mapped_column(Numeric(24, 4), nullable=True)
    source_provider: Mapped[DataProvider] = mapped_column(
        Enum(DataProvider, name="data_provider", values_callable=enum_values),
        nullable=False,
        default=DataProvider.OTHER,
    )
    source_url: Mapped[str | None] = mapped_column(String(2048), nullable=True)

    company: Mapped["Company"] = relationship(back_populates="balance_sheets")


class CashFlowStatement(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "cash_flow_statements"
    __table_args__ = (
        UniqueConstraint(
            "company_id",
            "fiscal_year",
            "fiscal_period",
            name="uq_cash_flow_statements_period",
        ),
        CheckConstraint("fiscal_year >= 1900", name="ck_cash_flow_statements_fiscal_year"),
        Index("ix_cash_flow_statements_company_year", "company_id", "fiscal_year"),
    )

    company_id: Mapped[str] = mapped_column(ForeignKey("companies.id", ondelete="CASCADE"))
    fiscal_year: Mapped[int] = mapped_column(nullable=False)
    fiscal_period: Mapped[FiscalPeriod] = mapped_column(
        Enum(FiscalPeriod, name="fiscal_period", values_callable=enum_values),
        nullable=False,
    )
    period_end_date: Mapped[date] = mapped_column(nullable=False)
    filing_date: Mapped[date | None] = mapped_column(nullable=True)
    currency_code: Mapped[str] = mapped_column(String(3), nullable=False, default="USD")
    operating_cash_flow: Mapped[Decimal | None] = mapped_column(Numeric(24, 4), nullable=True)
    capital_expenditures: Mapped[Decimal | None] = mapped_column(Numeric(24, 4), nullable=True)
    free_cash_flow: Mapped[Decimal | None] = mapped_column(Numeric(24, 4), nullable=True)
    investing_cash_flow: Mapped[Decimal | None] = mapped_column(Numeric(24, 4), nullable=True)
    financing_cash_flow: Mapped[Decimal | None] = mapped_column(Numeric(24, 4), nullable=True)
    dividends_paid: Mapped[Decimal | None] = mapped_column(Numeric(24, 4), nullable=True)
    share_repurchases: Mapped[Decimal | None] = mapped_column(Numeric(24, 4), nullable=True)
    source_provider: Mapped[DataProvider] = mapped_column(
        Enum(DataProvider, name="data_provider", values_callable=enum_values),
        nullable=False,
        default=DataProvider.OTHER,
    )
    source_url: Mapped[str | None] = mapped_column(String(2048), nullable=True)

    company: Mapped["Company"] = relationship(back_populates="cash_flow_statements")
