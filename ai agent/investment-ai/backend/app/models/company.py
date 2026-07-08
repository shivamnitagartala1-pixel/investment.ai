from __future__ import annotations

from typing import Any

from sqlalchemy import CheckConstraint, Enum, ForeignKey, Index, Numeric, String, Text, UniqueConstraint
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base, SoftDeleteMixin, TimestampMixin, UUIDPrimaryKeyMixin
from app.models.enums import CompanyStatus, enum_values


class Company(UUIDPrimaryKeyMixin, TimestampMixin, SoftDeleteMixin, Base):
    __tablename__ = "companies"
    __table_args__ = (
        UniqueConstraint("exchange", "ticker", name="uq_companies_exchange_ticker"),
        UniqueConstraint("cik", name="uq_companies_cik"),
        CheckConstraint("char_length(ticker) > 0", name="ck_companies_ticker_not_empty"),
        Index("ix_companies_sector_industry", "sector", "industry"),
        Index("ix_companies_name", "name"),
    )

    ticker: Mapped[str] = mapped_column(String(32), nullable=False)
    exchange: Mapped[str] = mapped_column(String(32), nullable=False)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    legal_name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    cik: Mapped[str | None] = mapped_column(String(32), nullable=True)
    lei: Mapped[str | None] = mapped_column(String(64), nullable=True)
    isin: Mapped[str | None] = mapped_column(String(32), nullable=True)
    currency_code: Mapped[str] = mapped_column(String(3), nullable=False, default="USD")
    country_code: Mapped[str | None] = mapped_column(String(2), nullable=True)
    sector: Mapped[str | None] = mapped_column(String(128), nullable=True)
    industry: Mapped[str | None] = mapped_column(String(128), nullable=True)
    website_url: Mapped[str | None] = mapped_column(String(2048), nullable=True)
    status: Mapped[CompanyStatus] = mapped_column(
        Enum(CompanyStatus, name="company_status", values_callable=enum_values),
        nullable=False,
        default=CompanyStatus.ACTIVE,
    )

    profile: Mapped["CompanyProfile | None"] = relationship(
        back_populates="company",
        cascade="all, delete-orphan",
        uselist=False,
    )
    financial_statements: Mapped[list["FinancialStatement"]] = relationship(back_populates="company")
    balance_sheets: Mapped[list["BalanceSheet"]] = relationship(back_populates="company")
    cash_flow_statements: Mapped[list["CashFlowStatement"]] = relationship(back_populates="company")
    historical_prices: Mapped[list["HistoricalStockPrice"]] = relationship(back_populates="company")
    technical_indicators: Mapped[list["TechnicalIndicator"]] = relationship(back_populates="company")
    annual_reports: Mapped[list["AnnualReport"]] = relationship(back_populates="company")
    quarterly_reports: Mapped[list["QuarterlyReport"]] = relationship(back_populates="company")
    earnings_call_transcripts: Mapped[list["EarningsCallTranscript"]] = relationship(
        back_populates="company"
    )
    news_articles: Mapped[list["NewsArticle"]] = relationship(back_populates="company")
    sentiment_results: Mapped[list["NewsSentiment"]] = relationship(back_populates="company")
    competitor_links: Mapped[list["Competitor"]] = relationship(
        back_populates="company",
        foreign_keys="Competitor.company_id",
    )
    competitor_backlinks: Mapped[list["Competitor"]] = relationship(
        back_populates="competitor_company",
        foreign_keys="Competitor.competitor_company_id",
    )
    valuation_results: Mapped[list["ValuationResult"]] = relationship(back_populates="company")
    investment_reports: Mapped[list["InvestmentReport"]] = relationship(back_populates="company")
    watchlist_items: Mapped[list["WatchlistItem"]] = relationship(back_populates="company")
    portfolio_holdings: Mapped[list["PortfolioHolding"]] = relationship(back_populates="company")
    ai_analysis_history: Mapped[list["AIAnalysisHistory"]] = relationship(back_populates="company")


class CompanyProfile(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "company_profiles"
    __table_args__ = (
        UniqueConstraint("company_id", name="uq_company_profiles_company_id"),
        Index("ix_company_profiles_market_cap", "market_cap"),
    )

    company_id: Mapped[str] = mapped_column(
        ForeignKey("companies.id", ondelete="CASCADE"),
        nullable=False,
    )
    business_description: Mapped[str | None] = mapped_column(Text, nullable=True)
    short_description: Mapped[str | None] = mapped_column(Text, nullable=True)
    ceo_name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    management_team: Mapped[dict[str, Any] | None] = mapped_column(JSONB, nullable=True)
    headquarters: Mapped[str | None] = mapped_column(String(255), nullable=True)
    employee_count: Mapped[int | None] = mapped_column(nullable=True)
    market_cap: Mapped[float | None] = mapped_column(Numeric(24, 4), nullable=True)
    geographic_presence: Mapped[dict[str, Any] | None] = mapped_column(JSONB, nullable=True)
    competitors_summary: Mapped[str | None] = mapped_column(Text, nullable=True)
    source_url: Mapped[str | None] = mapped_column(String(2048), nullable=True)
    source_metadata: Mapped[dict[str, Any] | None] = mapped_column(JSONB, nullable=True)

    company: Mapped["Company"] = relationship(back_populates="profile")
