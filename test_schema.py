
from models.schema import InvoiceSchema

sample_invoice = {
    "vendor_name": {
        "value": "ABC Technologies",
        "confidence": 0.98
    },
    "invoice_number": {
        "value": "INV-1001",
        "confidence": 0.95
    },
    "invoice_date": {
        "value": "2026-12-27",
        "confidence": 0.99
    },
    "customer_name": {
        "value": "John",
        "confidence": 0.92
    },
    "currency": {
        "value": "inr",
        "confidence": 0.99
    },
    "line_items": [
        {
            "description": {
                "value": "Laptop",
                "confidence": 0.97
            },
            "quantity": 1,
            "unit_price": 50000,
            "total": 50000
        }
    ],
    "subtotal": 50000,
    "tax_amount": 9000,
    "grand_total": 59000
}

invoice = InvoiceSchema.model_validate(sample_invoice)

print("SCHEMA VALIDATION SUCCESSFUL")
print(invoice.model_dump_json(indent=4))
