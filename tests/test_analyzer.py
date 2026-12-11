import unittest

from src.analyzer import analyze_requirement


class TestRequirementAnalyzer(unittest.TestCase):

    def test_incomplete_requirement(self):
        result = analyze_requirement(
            "The application should support..."
        )

        self.assertEqual(result.status, "needs_clarification")
        self.assertEqual(len(result.findings), 1)
        self.assertEqual(result.findings[0].category, "completeness")

    def test_ambiguous_requirement(self):
        result = analyze_requirement(
            "The website should load quickly and support many users. "
            "The checkout should be easy to use."
        )

        self.assertEqual(result.status, "analysis_complete")
        self.assertEqual(len(result.findings), 3)

        categories = {
            finding.category for finding in result.findings
        }

        self.assertEqual(
            categories,
            {"performance", "scalability", "usability"}
        )

    def test_no_detected_ambiguity(self):
        result = analyze_requirement(
            "The application must display the company name."
        )

        self.assertEqual(result.status, "analysis_complete")
        self.assertEqual(len(result.findings), 0)


if __name__ == "__main__":
    unittest.main()
