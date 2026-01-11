import os

ALLOWED_IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg"}


def get_image_extension(filename: str) -> str:
    return os.path.splitext(filename)[1].lower()


def is_supported_image(filename: str) -> bool:
    return get_image_extension(filename) in ALLOWED_IMAGE_EXTENSIONS
