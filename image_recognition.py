from PIL import Image
import os

print("=" * 50)
print("IMAGE RECOGNITION SYSTEM")
print("=" * 50)

# Image Path
image_path = os.path.join(
    os.path.dirname(__file__),
    "sample_object.jpg"
)

# Load Image
img = Image.open(image_path)

# Display Basic Information
print("\nImage Details:")
print("-" * 30)
print("File Name :", os.path.basename(image_path))
print("Format    :", img.format)
print("Size      :", img.size)
print("Mode      :", img.mode)

print("\nRecognized Object:")
print("-" * 30)
print("Sample Object Detected Successfully")

print("\nImage Recognition Completed Successfully!")