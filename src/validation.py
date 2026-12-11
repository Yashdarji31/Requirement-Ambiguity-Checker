
from pydantic import ValidationError

from schemas.output_schema import AnalysisError, RequirementRequest


def validate_requirement(
    raw_input: object,
) -> RequirementRequest | AnalysisError:
    """Validate raw requirement input before sending it to an LLM."""

    if not isinstance(raw_input, str):
        return AnalysisError(
            status="rejected",
            error_code="INVALID_INPUT",
            message="Requirement must be a string.",
        )

    if not raw_input.strip():
        return AnalysisError(
            status="rejected",
            error_code="INVALID_INPUT",
            message="Requirement cannot be empty.",
        )

    if len(raw_input.strip()) > 10000:
        return AnalysisError(
            status="rejected",
            error_code="INPUT_TOO_LONG",
            message="Requirement exceeds the maximum length of 10,000 characters.",
        )

    try:
        return RequirementRequest(requirement=raw_input)

    except ValidationError:
        return AnalysisError(
            status="rejected",
            error_code="VALIDATION_ERROR",
            message="Requirement failed schema validation.",
        )
