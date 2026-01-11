from pydantic import BaseModel
from typing import List


class Meta(BaseModel):
    input_types: List[str]
    confidence_score: float
    ambiguities_detected: bool


class Intent(BaseModel):
    summary: str
    problem_statement: str


class Requirements(BaseModel):
    functional: List[str]
    non_functional: List[str]


class Constraints(BaseModel):
    technical: List[str]
    business: List[str]


class ExpectedOutput(BaseModel):
    description: str
    format: str
    deliverables: List[str]


class RefinedPrompt(BaseModel):
    meta: Meta
    intent: Intent
    requirements: Requirements
    constraints: Constraints
    expected_output: ExpectedOutput
    open_questions: List[str]