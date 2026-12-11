import unittest
from pydantic import ValidationError

from schemas.output_schema import RequirementRequest, AnalysisError


class TestRequirementInputValidation(unittest.TestCase):

    def test_valid_requirement_is_accepted(self):
        request = RequirementRequest(
            requirement="The website should load quickly."
        )
        self.assertEqual(
            request.requirement,
            "The website should load quickly."
        )

    def test_none_input_is_rejected(self):
        with self.assertRaises(ValidationError):
            RequirementRequest(requirement=None)

    def test_numeric_input_is_rejected(self):
        with self.assertRaises(ValidationError):
            RequirementRequest(requirement=123)

    def test_empty_input_is_rejected(self):
        with self.assertRaises(ValidationError):
            RequirementRequest(requirement="")

    def test_whitespace_input_is_rejected(self):
        with self.assertRaises(ValidationError):
            RequirementRequest(requirement="   ")

    def test_oversized_input_is_rejected(self):
        with self.assertRaises(ValidationError):
            RequirementRequest(requirement="A" * 10001)


class TestStructuredError(unittest.TestCase):

    def test_invalid_input_error_structure(self):
        error = AnalysisError(
            status="rejected",
            error_code="INVALID_INPUT",
            message="Requirement must be a string."
        )

        self.assertEqual(error.status, "rejected")
        self.assertEqual(error.error_code, "INVALID_INPUT")


if __name__ == "__main__":
    unittest.main()
