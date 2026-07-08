from __future__ import annotations

from datetime import datetime
from decimal import Decimal
from typing import Any

from sqlalchemy import CheckConstraint, Enum, ForeignKey, Index, Numeric, String, Text, UniqueConstraint
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.base import Base, TimestampMixin, UUIDPrimaryKeyMixin
from app.models.enums import SentimentLabel, enum_values


class NewsArticle(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "news_articles"
    __table_args__ = (
        UniqueConstraint("source_url", name="uq_news_articles_source_url"),
        Index("ix_news_articles_company_published_at", "company_id", "published_at"),
        Index("ix_news_articles_publisher", "publisher"),
    )

    company_id: Mapped[str | None] = mapped_column(
        ForeignKey("companies.id", ondelete="CASCADE"),
        nullable=True,
    )
    headline: Mapped[str] = mapped_column(String(512), nullable=False)
    summary: Mapped[str | None] = mapped_column(Text, nullable=True)
    body: Mapped[str | None] = mapped_column(Text, nullable=True)
    publisher: Mapped[str | None] = mapped_column(String(255), nullable=True)
    author: Mapped[str | None] = mapped_column(String(255), nullable=True)
    published_at: Mapped[datetime] = mapped_column(nullable=False)
    source_url: Mapped[str] = mapped_column(String(2048), nullable=False)
    image_url: Mapped[str | None] = mapped_column(String(2048), nullable=True)
    language: Mapped[str] = mapped_column(String(16), nullable=False, default="en")
    tickers: Mapped[list[str] | None] = mapped_column(JSONB, nullable=True)
    content_hash: Mapped[str | None] = mapped_column(String(128), nullable=True)
    source_metadata: Mapped[dict[str, Any] | None] = mapped_column(JSONB, nullable=True)

    company: Mapped["Company | None"] = relationship(back_populates="news_articles")
    sentiment_results: Mapped[list["NewsSentiment"]] = relationship(
        back_populates="article",
        cascade="all, delete-orphan",
    )


class NewsSentiment(UUIDPrimaryKeyMixin, TimestampMixin, Base):
    __tablename__ = "news_sentiment"
    __table_args__ = (
        UniqueConstraint("article_id", "company_id", name="uq_news_sentiment_article_company"),
        CheckConstraint(
            "sentiment_score >= -1 AND sentiment_score <= 1",
            name="ck_news_sentiment_score_range",
        ),
        CheckConstraint(
            "confidence_score >= 0 AND confidence_score <= 1",
            name="ck_news_sentiment_confidence_range",
        ),
        Index("ix_news_sentiment_company_label", "company_id", "sentiment_label"),
    )

    article_id: Mapped[str] = mapped_column(ForeignKey("news_articles.id", ondelete="CASCADE"))
    company_id: Mapped[str] = mapped_column(ForeignKey("companies.id", ondelete="CASCADE"))
    sentiment_label: Mapped[SentimentLabel] = mapped_column(
        Enum(SentimentLabel, name="sentiment_label", values_callable=enum_values),
        nullable=False,
    )
    sentiment_score: Mapped[Decimal] = mapped_column(Numeric(6, 5), nullable=False)
    confidence_score: Mapped[Decimal | None] = mapped_column(Numeric(6, 5), nullable=True)
    model_name: Mapped[str | None] = mapped_column(String(128), nullable=True)
    rationale: Mapped[str | None] = mapped_column(Text, nullable=True)

    article: Mapped["NewsArticle"] = relationship(back_populates="sentiment_results")
    company: Mapped["Company"] = relationship(back_populates="sentiment_results")
