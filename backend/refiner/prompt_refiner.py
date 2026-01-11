from schema.prompt_schema import *
from typing import List


def refine_from_extraction(extracted: dict, input_types: List[str] = None) -> RefinedPrompt:
    if input_types is None:
        input_types = ["text"]
    
    open_questions = []

    if not extracted.get("intent_summary"):
        open_questions.append("What is the main intent?")

    if not extracted.get("expected_output_description"):
        open_questions.append("What is the expected output?")

    confidence = max(0.3, 1.0 - 0.2 * len(open_questions))

    return RefinedPrompt(
        meta=Meta(
            input_types=input_types,
            confidence_score=confidence,
            ambiguities_detected=len(open_questions) > 0
        ),
        intent=Intent(
            summary=extracted.get("intent_summary", ""),
            problem_statement=extracted.get("problem_statement", "")
        ),
        requirements=Requirements(
            functional=extracted.get("functional_requirements", []),
            non_functional=extracted.get("non_functional_requirements", [])
        ),
        constraints=Constraints(
            technical=extracted.get("technical_constraints", []),
            business=extracted.get("business_constraints", [])
        ),
        expected_output=ExpectedOutput(
            description=extracted.get("expected_output_description", ""),
            format=extracted.get("expected_output_format", ""),
            deliverables=extracted.get("deliverables", [])
        ),
        open_questions=open_questions
    )