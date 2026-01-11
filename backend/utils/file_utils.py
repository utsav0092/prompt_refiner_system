import os

ALLOWED_EXTENSIONS = {".pdf", ".docx"}


def get_file_extension(filename: str) -> str:
    return os.path.splitext(filename)[1].lower()


def is_supported_file(filename: str) -> bool:
    return get_file_extension(filename) in ALLOWED_EXTENSIONS