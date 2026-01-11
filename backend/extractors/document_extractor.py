import pdfplumber
from docx import Document
from utils.file_utils import get_file_extension


def extract_text_from_document(file_path: str) -> str:
    extension = get_file_extension(file_path)

    if extension == ".pdf":
        return _extract_pdf(file_path)

    if extension == ".docx":
        return _extract_docx(file_path)

    raise ValueError("Unsupported document format")


def _extract_pdf(file_path: str) -> str:
    text = []
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text.append(page_text)
    result = "\n".join(text)
    
    # Debug: Print extracted text preview (remove in production)
    print(f"[DEBUG] Extracted PDF text ({len(result)} chars): {result[:500]}...")
    
    return result


def _extract_docx(file_path: str) -> str:
    doc = Document(file_path)
    return "\n".join([para.text for para in doc.paragraphs if para.text.strip()])