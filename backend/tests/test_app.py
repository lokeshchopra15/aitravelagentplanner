import os
import sys
import unittest
from pathlib import Path

BACKEND_DIR = Path(__file__).resolve().parents[1]
APM_SCRIPTS_DIR = BACKEND_DIR.parent / ".apm" / "skills" / "ai-travel-agent-planner" / "scripts"

sys.path.insert(0, str(BACKEND_DIR))
sys.path.insert(0, str(APM_SCRIPTS_DIR))

from app import app  # noqa: E402
from validate_itinerary import validate_payload  # noqa: E402


class TravelAppTests(unittest.TestCase):
    def setUp(self):
        self.client = app.test_client()

    def test_health_endpoint(self):
        res = self.client.get("/api/health")
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertEqual(data["status"], "ok")
        self.assertEqual(data["brand"], "AI Travel Agent Planner")
        self.assertEqual(data["database"], "none (stateless)")

    def test_demo_data_endpoint(self):
        res = self.client.get("/api/demo-data")
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertGreaterEqual(len(data["presets"]), 4)
        self.assertGreaterEqual(len(data["destinations"]), 4)

    def test_plan_trip_requires_source_and_destination(self):
        res = self.client.post("/api/plan-trip", json={"source": "", "destination": ""})
        self.assertEqual(res.status_code, 400)

    def test_plan_trip_demo_mode_and_schema_validation(self):
        payload = {
            "source": "Mumbai, India",
            "destination": "Kyoto, Japan",
            "startDate": "2026-12-18",
            "endDate": "2026-12-20",
            "travelTime": "Morning Flight • Balanced Pace",
            "budget": 1800,
            "currency": "USD",
            "hotelPreference": "Boutique Hotel",
            "foodPreference": "Vegetarian-Friendly",
            "travellers": 2,
            "interests": ["Culture & History", "Food & Culinary"],
            "useDemoOnly": True,
        }
        res = self.client.post("/api/plan-trip", json=payload)
        self.assertEqual(res.status_code, 200)
        data = res.get_json()
        self.assertEqual(data["generationMode"], "demo")
        self.assertEqual(len(data["itinerary"]["days"]), 3)
        self.assertEqual(validate_payload(data), [])

    def test_agent_chat_fallback_without_key(self):
        prev_key = os.environ.pop("GEMINI_API_KEY", None)
        try:
            res = self.client.post(
                "/api/agent-chat",
                json={
                    "itinerary": {
                        "overview": {
                            "destination": "Kyoto",
                            "budget": 2000,
                            "currency": "USD",
                            "foodPreference": "Vegetarian",
                            "hotelPreference": "Boutique",
                            "startDate": "2026-12-18",
                            "endDate": "2026-12-20",
                            "travellers": 2,
                            "interests": ["Culture"],
                        },
                        "foodRecommendations": [
                            {"name": "Shigetsu", "specialty": "Shojin kaiseki"}
                        ],
                    },
                    "message": "Suggest food spots",
                    "history": [],
                },
            )
            self.assertEqual(res.status_code, 200)
            data = res.get_json()
            self.assertIn("Shigetsu", data["reply"])
        finally:
            if prev_key is not None:
                os.environ["GEMINI_API_KEY"] = prev_key


if __name__ == "__main__":
    unittest.main()
