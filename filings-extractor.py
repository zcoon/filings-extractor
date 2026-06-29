from pydantic import BaseModel, Field
from typing import Optional

class Financials(BaseModel):
    """The hard numbers — the verifiable cluster."""
    revenue: Optional[str] = Field(None, description="Total revenue for the period, e.g. '$1.2 billion'")
    net_income: Optional[str] = Field(None, description="Net income for the period")
    eps: Optional[str] = Field(None, description="Earnings per share (EPS)")

class FilingExtract(BaseModel):
    """The full structured output we want from a filing."""
    company_name: Optional[str] = Field(None, description="The company's name")
    ticker: Optional[str] = Field(None, description="Stock ticker symbol, e.g. 'AAPL'")
    period: Optional[str] = Field(None, description="Reporting period, e.g. 'Q3 2025'")
    financials: Financials = Field(default_factory=Financials, description="The hard financial numbers")
    guidance: Optional[str] = Field(None, description="Forward-looking guidance, if any")
    key_risks: list[str] = Field(default_factory=list, description="Key risks mentioned")