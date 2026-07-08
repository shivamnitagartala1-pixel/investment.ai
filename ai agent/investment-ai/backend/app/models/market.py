from __future__ import annotations

from datetime import date
from decimal import Decimal

from sqlalchemy import CheckConstraint, ForeignKey, Index, Numeric, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base, TimestampMixin, UUIDPrimaryKeyMixin


class HistoricalStockPrice(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "historical_stock_prices"
    __table_args__ = (
        UniqueConstraint("company_id", "price_date", name="uq_historical_stock_prices_company_date"),
        CheckConstraint("volume >= 0", name="ck_historical_stock_prices_volume_non_negative"),
        CheckConstraint("high_price >= low_price", name="ck_historical_stock_prices_high_gte_low"),
        Index("ix_historical_stock_prices_company_date", "company_id", "price_date"),
    )

    company_id: Mapped[str] = mapped_column(ForeignKey("companies.id", ondelete="CASCADE"))
    price_date: Mapped[date] = mapped_column(nullable=False)
    open_price: Mapped[Decimal | None] = mapped_column(Numeric(18, 6), nullable=True)
    high_price: Mapped[Decimal | None] = mapped_column(Numeric(18, 6), nullable=True)
    low_price: Mapped[Decimal | None] = mapped_column(Numeric(18, 6), nullable=True)
    close_price: Mapped[Decimal | None] = mapped_column(Numeric(18, 6), nullable=True)
    adjusted_close_price: Mapped[Decimal | None] = mapped_column(Numeric(18, 6), nullable=True)
    volume: Mapped[int | None] = mapped_column(nullable=True)
    currency_code: Mapped[str] = mapped_column(String(3), nullable=False, default="USD")
    source_provider: Mapped[str | None] = mapped_column(String(64), nullable=True)

    company: Mapped["Company"] = relationship(back_populates="historical_prices")


class TechnicalIndicator(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "technical_indicators"
    __table_args__ = (
        UniqueConstraint("company_id", "indicator_date", name="uq_technical_indicators_company_date"),
        Index("ix_technical_indicators_company_date", "company_id", "indicator_date"),
    )

    company_id: Mapped[str] = mapped_column(ForeignKey("companies.id", ondelete="CASCADE"))
    indicator_date: Mapped[date] = mapped_column(nullable=False)
    sma_50: Mapped[Decimal | None] = mapped_column(Numeric(18, 6), nullable=True)
    sma_200: Mapped[Decimal | None] = mapped_column(Numeric(18, 6), nullable=True)
    rsi_14: Mapped[Decimal | None] = mapped_column(Numeric(10, 6), nullable=True)
    macd: Mapped[Decimal | None] = mapped_column(Numeric(18, 6), nullable=True)
    macd_signal: Mapped[Decimal | None] = mapped_column(Numeric(18, 6), nullable=True)
    macd_histogram: Mapped[Decimal | None] = mapped_column(Numeric(18, 6), nullable=True)
    atr_14: Mapped[Decimal | None] = mapped_column(Numeric(18, 6), nullable=True)
    support_level: Mapped[Decimal | None] = mapped_column(Numeric(18, 6), nullable=True)
    resistance_level: Mapped[Decimal | None] = mapped_column(Numeric(18, 6), nullable=True)
    volatility_30d: Mapped[Decimal | None] = mapped_column(Numeric(10, 6), nullable=True)
    drawdown_pct: Mapped[Decimal | None] = mapped_column(Numeric(10, 6), nullable=True)
    beta: Mapped[Decimal | None] = mapped_column(Numeric(10, 6), nullable=True)

    company: Mapped["Company"] = relationship(back_populates="technical_indicators")
