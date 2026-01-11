from schema.prompt_schema import RefinedPrompt


def validate_prompt(prompt: RefinedPrompt):
    """
    Validation strategy:
    - Missing intent → allowed but marked ambiguous
    - Missing expected output → reject
    """

    # Allow missing intent (handled via ambiguities & open questions)
    if not prompt.intent.summary.strip():
        return True, ""

    # Expected output is still mandatory
    if not prompt.expected_output.description.strip():
        return False, "Missing expected output"

    return True, ""