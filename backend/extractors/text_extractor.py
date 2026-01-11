import json
import re
from services.llm_services import call_llm

# Strong, strict system prompt
SYSTEM_PROMPT = """
You are an information extraction engine that analyzes text to extract structured prompt information.

Your task is to analyze the provided text and extract the following information:
- intent_summary: A brief summary of what the user wants to accomplish
- problem_statement: The problem or challenge being addressed
- functional_requirements: List of specific features or functionality needed
- non_functional_requirements: List of quality attributes (performance, security, scalability, etc.)
- technical_constraints: List of technical limitations or requirements (languages, platforms, tools, etc.)
- business_constraints: List of business limitations (budget, timeline, resources, etc.)
- expected_output_description: Description of what the final output should be
- expected_output_format: The format of the output (document, code, diagram, etc.)
- deliverables: List of specific items to be delivered

MANDATORY RULES:
- Output ONLY valid JSON
- Do NOT include explanations, markdown, or code fences
- Extract as much relevant information as possible from the text
- If a field cannot be determined, use empty string "" or empty array []
- Be thorough and extract all relevant details

JSON SCHEMA:
{
  "intent_summary": "",
  "problem_statement": "",
  "functional_requirements": [],
  "non_functional_requirements": [],
  "technical_constraints": [],
  "business_constraints": [],
  "expected_output_description": "",
  "expected_output_format": "",
  "deliverables": []
}
"""

def _extract_json(llm_output: str) -> dict:
    """
    Safely extract JSON from LLM output.
    Tries direct parse, then regex extraction.
    """
    # Attempt direct parse
    try:
        return json.loads(llm_output)
    except json.JSONDecodeError:
        pass

    # Attempt to extract JSON substring
    match = re.search(r"\{.*\}", llm_output, re.DOTALL)
    if match:
        try:
            return json.loads(match.group())
        except json.JSONDecodeError:
            pass

    # If all attempts fail
    raise ValueError("LLM returned invalid JSON")


def extract_from_text(text: str) -> dict:
    """
    Extract structured information from raw text using LLM.
    Returns a dictionary conforming to extraction schema.
    """
    if not text or not text.strip():
        raise ValueError("Input text is empty")

    llm_response = call_llm(SYSTEM_PROMPT, text)
    
    # Debug: Print LLM response (remove in production)
    print(f"[DEBUG] LLM Response: {llm_response[:500]}...")
    
    return _extract_json(llm_response)
