
from datetime import date
from typing import Optional
from pydantic import BaseModel, Field, ConfigDict, field_validator


class ExtractedField(BaseModel):
    value: Optional[str] = None
    confidence: float = Field(ge=0.0, le=1.0)
    needs_review: bool = False


class LineItem(BaseModel):
    description: ExtractedField
    quantity: Optional[float] = None
    unit_price: Optional[float] = None
    total: Optional[float] = None


class InvoiceSchema(BaseModel):
    model_config = ConfigDict(extra="forbid")

    vendor_name: ExtractedField
    invoice_number: ExtractedField
    invoice_date: ExtractedField
    customer_name: ExtractedField
    currency: ExtractedField
    line_items: list[LineItem]
    subtotal: Optional[float] = None
    tax_amount: Optional[float] = None
    grand_total: Optional[float] = None

    @field_validator("invoice_date")
    @classmethod
    def validate_invoice_date(cls, value):
        if value.value:
            date.fromisoformat(value.value)
        return value

    @field_validator("currency")
    @classmethod
    def validate_currency(cls, value):
        if value.value:
            value.value = value.value.upper()
        return value
