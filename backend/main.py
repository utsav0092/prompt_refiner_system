from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
import shutil
import os
import uuid

from models.api_models import SuccessResponse, RejectionResponse
from extractors.text_extractor import extract_from_text
from extractors.document_extractor import extract_text_from_document
from extractors.image_extractor import extract_text_from_image
from refiner.prompt_refiner import refine_from_extraction
from validator.validator import validate_prompt
from utils.file_utils import is_supported_file
from utils.image_utils import is_supported_image

app = FastAPI(title="Multi-Modal Prompt Refinement System")

# CORS configuration for frontend integration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
def health_check():
    return {"status": "running"}


@app.post("/refine", response_model=SuccessResponse | RejectionResponse)
def refine_prompt(
    text: str | None = Form(default=None),
    file: UploadFile | None = File(default=None),
):
    if not text and not file:
        return RejectionResponse(
            status="rejected",
            reason="Either text or file input is required"
        )

    combined_text = ""
    input_types = []

    # 1️⃣ Handle text input
    if text:
        combined_text += text.strip() + "\n"
        input_types.append("text")

    # 2️⃣ Handle file input (IMAGE FIRST, THEN DOCUMENT)
    if file:
        temp_filename = f"temp_{uuid.uuid4()}_{file.filename}"
        temp_path = os.path.join(".", temp_filename)

        with open(temp_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        try:
            # IMAGE OCR
            if is_supported_image(file.filename):
                extracted_text = extract_text_from_image(temp_path)
                input_types.append("image")

            # DOCUMENT PARSING
            elif is_supported_file(file.filename):
                extracted_text = extract_text_from_document(temp_path)
                input_types.append("document")

            # UNSUPPORTED
            else:
                return RejectionResponse(
                    status="rejected",
                    reason="Unsupported file type. Allowed: PDF, DOCX, PNG, JPG, JPEG."
                )

            combined_text += extracted_text

        finally:
            os.remove(temp_path)

    if not combined_text.strip():
        return RejectionResponse(
            status="rejected",
            reason="Extracted content is empty"
        )

    # 3️⃣ LLM extraction
    try:
        extracted = extract_from_text(combined_text)
    except Exception as e:
        return RejectionResponse(
            status="rejected",
            reason=str(e)
        )

    # 4️⃣ Refinement + validation
    refined_prompt = refine_from_extraction(extracted, input_types)
    is_valid, reason = validate_prompt(refined_prompt)

    if not is_valid:
        return RejectionResponse(
            status="rejected",
            reason=reason
        )

    return SuccessResponse(
        status="success",
        data=refined_prompt
    )