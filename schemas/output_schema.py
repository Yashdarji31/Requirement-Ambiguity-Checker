from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


# --------------------------------------------------
# 1. COMMON CONFIGURATION
# --------------------------------------------------

class StrictBaseModel(BaseModel):
    """
    Common configuration for all project models.

    extra='forbid':
        Reject unexpected fields.

    strict=True:
        Avoid unwanted automatic type coercion.

    str_strip_whitespace=True:
        Remove leading and trailing whitespace.
    """

    model_config = ConfigDict(
        extra="forbid",
        strict=True,
        str_strip_whitespace=True
    )


# --------------------------------------------------
# 2. INPUT REQUEST MODEL
# --------------------------------------------------

class RequirementRequest(StrictBaseModel):
    """
    Validates the requirement submitted by the user.
    """

    requirement: str = Field(
        min_length=1,
        max_length=10000,
        description="Business or software requirement submitted for analysis."
    )


# --------------------------------------------------
# 3. UNCERTAINTY MODEL
# --------------------------------------------------

class Uncertainty(StrictBaseModel):
    """
    Describes uncertainty in the analysis.
    """

    level: Literal[
        "low",
        "medium",
        "high"
    ]

    reason: str = Field(
        min_length=1,
        description="Explanation of why uncertainty exists."
    )


# --------------------------------------------------
# 4. AMBIGUITY FINDING MODEL
# --------------------------------------------------

class AmbiguityFinding(StrictBaseModel):
    """
    Represents one detected ambiguous requirement.
    """

    original_text: str = Field(
        min_length=1,
        description="Exact ambiguous text taken from the original input."
    )

    category: Literal[
        "performance",
        "scalability",
        "usability",
        "security",
        "access_control",
        "completeness",
        "functionality",
        "reliability",
        "privacy",
        "maintainability",
        "other"
    ]

    explanation: str = Field(
        min_length=1,
        description="Explanation of why the requirement is ambiguous."
    )

    evidence: str = Field(
        min_length=1,
        description="Supporting context from the original requirement."
    )

    clarification_questions: list[str] = Field(
        min_length=1,
        description="Questions that help clarify the ambiguity."
    )


# --------------------------------------------------
# 5. MAIN ANALYSIS RESPONSE MODEL
# --------------------------------------------------

class AnalysisResponse(StrictBaseModel):
    """
    Standardized response returned by the AI analyzer.
    """

    status: Literal[
        "analysis_complete",
        "needs_clarification"
    ]

    summary: str = Field(
        min_length=1,
        description="Short summary of the requirement analysis."
    )

    findings: list[AmbiguityFinding]

    uncertainty: Uncertainty

    limitations: list[str] = Field(
        default_factory=list,
        description="Limitations affecting the analysis."
    )


# --------------------------------------------------
# 6. INPUT ERROR RESPONSE MODEL
# --------------------------------------------------

class AnalysisError(StrictBaseModel):
    """
    Standardized error response for invalid requests.
    """

    status: Literal["rejected"]

    error_code: Literal[
        "INVALID_INPUT",
        "INPUT_TOO_LONG",
        "VALIDATION_ERROR"
    ]

    message: str = Field(
        min_length=1,
        description="Human-readable validation error."
    )


# --------------------------------------------------
# 7. AI SERVICE ERROR RESPONSE MODEL
# --------------------------------------------------

class AnalysisServiceError(StrictBaseModel):
    """
    Standardized error response for AI provider failures.
    """

    status: Literal["error"]

    error_code: Literal[
        "MODEL_UNAVAILABLE",
        "MODEL_ERROR"
    ]

    message: str = Field(
        min_length=1,
        description="Safe message describing the AI service failure."
    )