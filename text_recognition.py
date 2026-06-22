import pytesseract
from PIL import Image
import os
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

print("=" * 50)
print("TEXT RECOGNITION SYSTEM")
print("=" * 50)

# Image Path
image_path = os.path.join(
    os.path.dirname(__file__),
    "sample_text_image.png"
)

# Open Image
img = Image.open(image_path)

# Extract Text
text = pytesseract.image_to_string(img)

print("\nRecognized Text:")
print("-" * 30)
print(text)

print("\nText Recognition Completed Successfully!")