
from services.validation import validate_document_image

result = validate_document_image(
    "uploads/sample_invoice.jpg"
)

print("\n===== DOCUMENT QUALITY REPORT =====")
print(result)
