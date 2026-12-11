import unittest

from app import app


class TestAnalysisAPI(unittest.TestCase):

    def setUp(self):
        self.client = app.test_client()

    def test_valid_requirement(self):
        response = self.client.post(
            "/analyze",
            json={
                "requirement": (
                    "The website should load quickly and support many users. "
                    "The checkout should be easy to use."
                )
            },
        )

        self.assertEqual(response.status_code, 200)

        data = response.get_json()

        self.assertEqual(data["status"], "analysis_complete")
        self.assertEqual(len(data["findings"]), 3)

    def test_empty_requirement(self):
        response = self.client.post(
            "/analyze",
            json={"requirement": ""},
        )

        self.assertEqual(response.status_code, 400)

        data = response.get_json()

        self.assertEqual(data["status"], "rejected")
        self.assertEqual(data["error_code"], "INVALID_INPUT")

    def test_missing_requirement(self):
        response = self.client.post(
            "/analyze",
            json={},
        )

        self.assertEqual(response.status_code, 400)

    def test_non_string_requirement(self):
        response = self.client.post(
            "/analyze",
            json={"requirement": 123},
        )

        self.assertEqual(response.status_code, 400)

    def test_malformed_json(self):
        response = self.client.post(
            "/analyze",
            data="{invalid json",
            content_type="application/json",
        )

        self.assertEqual(response.status_code, 400)


if __name__ == "__main__":
    unittest.main()
