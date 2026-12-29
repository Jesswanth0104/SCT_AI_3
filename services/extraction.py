
import json

from pydantic import ValidationError
from services.validation import validate_document_image
from models.schema import InvoiceSchema
from services.vision import analyze_invoice_image


def extract_and_validate_invoice(image_path: str):
    print("\n[0] Checking document quality...")

    quality_result = validate_document_image(image_path)

    if not quality_result["valid"]:
        raise ValueError(
            "Document quality check failed: "
            + "; ".join(quality_result["issues"])
        )

    print("[0] Document quality check passed!")
    print("\n[1] Analyzing invoice with Gemini...")

    raw_result = analyze_invoice_image(image_path)

    print("[2] Parsing Gemini JSON...")

    try:
        data = json.loads(raw_result)
    except json.JSONDecodeError as error:
        raise ValueError(
            f"Gemini returned invalid JSON: {error}"
        )

    print("[3] Validating with Pydantic...")

    try:
        invoice = InvoiceSchema.model_validate(data)
    except ValidationError as error:
        print("\nSCHEMA VALIDATION FAILED")
        print(error)
        raise

    print("[4] Checking confidence levels...")

    fields = {
        "vendor_name": invoice.vendor_name,
        "invoice_number": invoice.invoice_number,
        "invoice_date": invoice.invoice_date,
        "customer_name": invoice.customer_name,
        "currency": invoice.currency,
    }

    review_fields = []

    for name, field in fields.items():
        if field.confidence < 0.75 or not field.value:
            field.needs_review = True
            review_fields.append(name)

    for index, item in enumerate(invoice.line_items):
        field = item.description

        if field.confidence < 0.75 or not field.value:
            field.needs_review = True
            review_fields.append(
                f"line_items[{index}].description"
            )

    print("[5] Checking invoice totals...")

    calculated_total = None

    if invoice.subtotal is not None and invoice.tax_amount is not None:
        calculated_total = round(
            invoice.subtotal + invoice.tax_amount, 2
        )

    arithmetic_warning = (
        calculated_total is not None
        and invoice.grand_total is not None
        and abs(calculated_total - invoice.grand_total) > 0.01
    )

    result = {
        "invoice": invoice.model_dump(mode="json"),
        "validation": {
            "schema_valid": True,
            "low_confidence_fields": review_fields,
            "arithmetic_warning": arithmetic_warning,
            "calculated_total": calculated_total,
            "extracted_total": invoice.grand_total
        }
    }

    return result
