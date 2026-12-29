
import json

from services.extraction import extract_and_validate_invoice

result = extract_and_validate_invoice(
    "uploads/sample_invoice.jpg"
)

print("\n===== FINAL VALIDATED OUTPUT =====")

print(json.dumps(result, indent=4))

with open("outputs/invoice_result.json", "w", encoding="utf-8") as file:
    json.dump(result, file, indent=4)

print("\nJSON successfully saved!")
