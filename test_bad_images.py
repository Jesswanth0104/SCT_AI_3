
from PIL import Image, ImageFilter
from services.validation import validate_document_image

# Create a blank white image
blank = Image.new("RGB", (1240, 1754), "white")
blank.save("uploads/blank_test.png")

# Create a blurry version of the sample invoice
original = Image.open("uploads/sample_invoice.jpg")
blurry = original.filter(ImageFilter.GaussianBlur(radius=10))
blurry.save("uploads/blurry_test.png")

print("\n===== BLANK IMAGE TEST =====")
print(validate_document_image("uploads/blank_test.png"))

print("\n===== BLURRY IMAGE TEST =====")
print(validate_document_image("uploads/blurry_test.png"))
