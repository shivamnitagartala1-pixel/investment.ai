from enum import StrEnum
from typing import TypeVar

EnumT = TypeVar("EnumT", bound=StrEnum)


def enum_values(enum_class: type[EnumT]) -> list[str]:
    return [item.value for item in enum_class]


class UserRole(StrEnum):
    ADMIN = "admin"
    ANALYST = "analyst"
    VIEWER = "viewer"


class UserStatus(StrEnum):
    ACTIVE = "active"
    INVITED = "invited"
    DISABLED = "disabled"


class CompanyStatus(StrEnum):
    ACTIVE = "active"
    INACTIVE = "inactive"
    DELISTED = "delisted"


class FiscalPeriod(StrEnum):
    FY = "fy"
    Q1 = "q1"
    Q2 = "q2"
    Q3 = "q3"
    Q4 = "q4"


class DataProvider(StrEnum):
    FINANCIAL_MODELING_PREP = "financial_modeling_prep"
    FINNHUB = "finnhub"
    YAHOO_FINANCE = "yahoo_finance"
    SEC = "sec"
    MANUAL = "manual"
    OTHER = "other"


class FilingFormType(StrEnum):
    FORM_10_K = "10-K"
    FORM_10_Q = "10-Q"
    FORM_8_K = "8-K"
    S_1 = "S-1"
    OTHER = "OTHER"


class DocumentProcessingStatus(StrEnum):
    PENDING = "pending"
    PROCESSED = "processed"
    FAILED = "failed"


class SentimentLabel(StrEnum):
    VERY_NEGATIVE = "very_negative"
    NEGATIVE = "negative"
    NEUTRAL = "neutral"
    POSITIVE = "positive"
    VERY_POSITIVE = "very_positive"


class CompetitorRelationshipType(StrEnum):
    DIRECT = "direct"
    INDIRECT = "indirect"
    PEER = "peer"
    USER_DEFINED = "user_defined"


class ValuationMethod(StrEnum):
    DCF = "dcf"
    PE = "pe"
    PEG = "peg"
    EV_EBITDA = "ev_ebitda"
    PB = "pb"
    COMPOSITE = "composite"


class InvestmentRecommendation(StrEnum):
    BUY = "buy"
    HOLD = "hold"
    SELL = "sell"


class ReportStatus(StrEnum):
    DRAFT = "draft"
    COMPLETED = "completed"
    FAILED = "failed"
    ARCHIVED = "archived"


class WatchlistVisibility(StrEnum):
    PRIVATE = "private"
    SHARED = "shared"


class HoldingStatus(StrEnum):
    OPEN = "open"
    CLOSED = "closed"


class AIAnalysisType(StrEnum):
    COMPANY_PROFILE = "company_profile"
    FINANCIAL_ANALYSIS = "financial_analysis"
    TECHNICAL_ANALYSIS = "technical_analysis"
    FILING_ANALYSIS = "filing_analysis"
    NEWS_SENTIMENT = "news_sentiment"
    COMPETITOR_ANALYSIS = "competitor_analysis"
    VALUATION = "valuation"
    INVESTMENT_DECISION = "investment_decision"


class AIAnalysisStatus(StrEnum):
    QUEUED = "queued"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELED = "canceled"
