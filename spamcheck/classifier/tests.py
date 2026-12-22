from django.test import SimpleTestCase
from . import ml

class SpamTests(SimpleTestCase):
    def test_predictions(self):
        self.assertEqual(ml.classify("WINNER! Claim your free prize now, call 09061701461")["label"], "spam")
        self.assertEqual(ml.classify("Are we still meeting for lunch today?")["label"], "not spam")
        self.assertEqual(ml.classify("zzqx")["label"], "unknown")

    def test_pages_and_api(self):
        self.assertContains(self.client.post("/", {"message": "see you at home"}), "Likely not spam")
        self.assertEqual(self.client.get("/performance/").status_code, 200)
        ok = self.client.post("/api/classify/", {"message": "hello"}, content_type="application/json")
        self.assertEqual(ok.status_code, 200)
        self.assertEqual(self.client.post("/api/classify/", "x", content_type="application/json").status_code, 400)
