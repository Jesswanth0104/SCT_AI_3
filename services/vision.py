
import mimetypes
from pathlib import Path

from google.genai import types

from config import get_gemini_client, GEMINI_MODEL


INVOICE_EXTRACTION_PROMPT = """
You are an expert document intelligence system.

Analyze the provided invoice image and extract its information.

Return ONLY valid JSON with this structure:

{
    "vendor_name": {
        "value": "string or null",
        "confidence": 0.0,
        "needs_review": false
    },
    "invoice_number": {
        "value": "string or null",
        "confidence": 0.0,
        "needs_review": false
    },
    "invoice_date": {
        "value": "YYYY-MM-DD or null",
        "confidence": 0.0,
        "needs_review": false
    },
    "customer_name": {
        "value": "string or null",
        "confidence": 0.0,
        "needs_review": false
    },
    "currency": {
        "value": "ISO currency code or null",
        "confidence": 0.0,
        "needs_review": false
    },
    "line_items": [],
    "subtotal": null,
    "tax_amount": null,
    "grand_total": null
}

Each line item must contain:
- description: ExtractedField object
- quantity: number or null
- unit_price: number or null
- total: number or null

IMPORTANT:
1. Never invent missing information.
2. Use null when a field cannot be read.
3. Confidence must be between 0.0 and 1.0.
4. Set needs_review to true when confidence is below 0.75
   or the field is unreadable.
5. Convert dates to YYYY-MM-DD when unambiguous.
6. Preserve the original meaning of all extracted values.
7. Return JSON only, without Markdown.
"""


def analyze_invoice_image(image_path: str) -> str:

    path = Path(image_path)

    if not path.exists():
        raise FileNotFoundError(f"Image not found: {path}")

    mime_type, _ = mimetypes.guess_type(path)

    if not mime_type or not mime_type.startswith("image/"):
        raise ValueError("Unsupported image file.")

    client = get_gemini_client()

    image_bytes = path.read_bytes()

    image_part = types.Part.from_bytes(
        data=image_bytes,
        mime_type=mime_type
    )

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=[
            INVOICE_EXTRACTION_PROMPT,
            image_part
        ]
    )

    if not response.text:
        raise ValueError("Gemini returned an empty response.")

    return response.text
