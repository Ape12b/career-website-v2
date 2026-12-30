import unittest
from app import app


class JobApiTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_list_and_filter(self):
        response = self.client.get("/api/jobs")
        self.assertEqual(response.status_code, 200)
        jobs = response.get_json()
        self.assertEqual([job["id"] for job in jobs], [1, 2, 3, 4])
        self.assertEqual([job["id"] for job in self.client.get("/api/jobs?location=%20REMOTE%20").get_json()], [3])
        self.assertEqual(self.client.get("/api/jobs?location=none").get_json(), [])

    def test_detail_and_missing(self):
        self.assertEqual(self.client.get("/api/jobs/1").get_json()["id"], 1)
        missing = self.client.get("/api/jobs/100")
        self.assertEqual(missing.status_code, 404)
        self.assertIn("error", missing.get_json())

    def test_example_home_does_not_offer_external_applications(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 200)
        html = response.get_data(as_text=True)
        self.assertIn("/static/banner.jpeg", html)
        self.assertIn("not actual vacancies", html)
        self.assertIn("/api/jobs/1", html)
        self.assertNotIn("mailto:", html)


if __name__ == "__main__":
    unittest.main()
