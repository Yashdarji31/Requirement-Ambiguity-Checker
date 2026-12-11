
import unittest

from schemas.output_schema import AnalysisError, RequirementRequest
from src.validation import validate_requirement


class TestApplicationValidation(unittest.TestCase):

    def test_valid_requirement(self):
        result = validate_requirement(
            "The website should load quickly."
        )

        self.assertIsInstance(result, RequirementRequest)
        self.assertEqual(
            result.requirement,
            "The website should load quickly."
        )

    def test_none_input(self):
        result = validate_requirement(None)

        self.assertIsInstance(result, AnalysisError)
        self.assertEqual(result.error_code, "INVALID_INPUT")

    def test_numeric_input(self):
        result = validate_requirement(123)

        self.assertIsInstance(result, AnalysisError)
        self.assertEqual(result.error_code, "INVALID_INPUT")

    def test_empty_input(self):
        result = validate_requirement("")

        self.assertIsInstance(result, AnalysisError)
        self.assertEqual(result.error_code, "INVALID_INPUT")

    def test_whitespace_input(self):
        result = validate_requirement("   ")

        self.assertIsInstance(result, AnalysisError)
        self.assertEqual(result.error_code, "INVALID_INPUT")

    def test_oversized_input(self):
        result = validate_requirement("A" * 10001)

        self.assertIsInstance(result, AnalysisError)
        self.assertEqual(result.error_code, "INPUT_TOO_LONG")


if __name__ == "__main__":
    unittest.main()
