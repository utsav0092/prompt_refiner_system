from PIL import Image
import pytesseract
import os

# POINT TESSERACT TO YOUR ACTUAL PATH
# Can be overridden via TESSERACT_PATH environment variable
tesseract_path = os.getenv("TESSERACT_PATH", r"D:\python_helper\tesseract.exe")
pytesseract.pytesseract.tesseract_cmd = tesseract_path


def extract_text_from_image(file_path: str) -> str:
    try:
        image = Image.open(file_path)
        text = pytesseract.image_to_string(image)
        return text.strip()
    except Exception as e:
        raise ValueError(f"Image OCR failed: {str(e)}")