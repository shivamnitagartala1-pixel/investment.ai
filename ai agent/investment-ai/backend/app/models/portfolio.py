from __future__ import annotations

from datetime import date
from decimal import Decimal

from sqlalchemy import CheckConstraint, Enum, ForeignKey, Index, Numeric, String, Text, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base, SoftDeleteMixin, TimestampMixin, UUIDPrimaryKeyMixin
from app.models.enums import HoldingStatus, enum_values


class Portfolio(UUIDPrimaryKeyMixin, TimestampMixin, SoftDeleteMixin, Base):
    __tablename__ = "portfolios"
    __table_args__ = (
        UniqueConstraint("user_id", "name", name="uq_portfolios_user_name"),
        Index("ix_portfolios_user_created_at", "user_id", "created_at"),
    )

    user_id: Mapped[str] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"))
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    base_currency: Mapped[str] = mapped_column(String(3), nullable=False, default="USD")

    user: Mapped["User"] = relationship(back_populates="portfolios")
    holdings: Mapped[list["PortfolioHolding"]] = relationship(
        back_populates="portfolio",
        cascade="all, delete-orphan",
    )


class PortfolioHolding(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "portfolio_holdings"
    __table_args__ = (
        UniqueConstraint("portfolio_id", "company_id", name="uq_portfolio_holdings_company"),
        CheckConstraint("quantity >= 0", name="ck_portfolio_holdings_quantity_non_negative"),
        CheckConstraint(
            "average_cost IS NULL OR average_cost >= 0",
            name="ck_portfolio_holdings_average_cost_non_negative",
        ),
        Index("ix_portfolio_holdings_portfolio_status", "portfolio_id", "status"),
    )

    portfolio_id: Mapped[str] = mapped_column(ForeignKey("portfolios.id", ondelete="CASCADE"))
    company_id: Mapped[str] = mapped_column(ForeignKey("companies.id", ondelete="CASCADE"))
    quantity: Mapped[Decimal] = mapped_column(Numeric(24, 8), nullable=False)
    average_cost: Mapped[Decimal | None] = mapped_column(Numeric(18, 6), nullable=True)
    currency_code: Mapped[str] = mapped_column(String(3), nullable=False, default="USD")
    status: Mapped[HoldingStatus] = mapped_column(
        Enum(HoldingStatus, name="holding_status", values_callable=enum_values),
        nullable=False,
        default=HoldingStatus.OPEN,
    )
    opened_at: Mapped[date | None] = mapped_column(nullable=True)
    closed_at: Mapped[date | None] = mapped_column(nullable=True)
    notes: Mapped[str | None] = mapped_column(Text, nullable=True)

    portfolio: Mapped["Portfolio"] = relationship(back_populates="holdings")
    company: Mapped["Company"] = relationship(back_populates="portfolio_holdings")
