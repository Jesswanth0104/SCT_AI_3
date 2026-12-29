
from services.vision import analyze_invoice_image

image_path = "uploads/sample_invoice.jpg"

try:
    result = analyze_invoice_image(image_path)

    print("\n===== GEMINI INVOICE EXTRACTION =====\n")
    print(result)

except Exception as error:
    print(f"Extraction failed: {error}")
