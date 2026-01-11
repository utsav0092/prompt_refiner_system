from pydantic import BaseModel
from typing import Optional
from schema.prompt_schema import RefinedPrompt


class RefineRequest(BaseModel):
    text: Optional[str] = None


class SuccessResponse(BaseModel):
    status: str
    data: RefinedPrompt


class RejectionResponse(BaseModel):
    status: str
    reason: str