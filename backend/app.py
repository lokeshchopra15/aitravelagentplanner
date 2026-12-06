import os
from pathlib import Path
from dotenv import load_dotenv
from flask import Flask, jsonify, request, send_from_directory
from flask_cors import CORS

from demo_data import DEMO_PRESETS, DEMO_SHOWCASE_DESTINATIONS
from gemini_service import chat_with_travel_agent, generate_itinerary_with_gemini

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent
LOCAL_DIST_DIR = BASE_DIR.parent / "frontend" / "dist"
DOCKER_STATIC_DIR = BASE_DIR / "static"
STATIC_DIR = DOCKER_STATIC_DIR if DOCKER_STATIC_DIR.exists() else LOCAL_DIST_DIR

app = Flask(__name__, static_folder=None)
CORS(app)


@app.get("/api/health")
def health():
    has_key = bool(os.getenv("GEMINI_API_KEY", "").strip())
    return jsonify(
        {
            "status": "ok",
            "brand": "AI Travel Agent Planner",
            "database": "none (stateless)",
            "auth": "none (no login required)",
            "geminiConfigured": has_key,
        }
    )


@app.get("/api/demo-data")
def get_demo_data():
    return jsonify(
        {
            "brand": "AI Travel Agent Planner",
            "presets": DEMO_PRESETS,
            "destinations": DEMO_SHOWCASE_DESTINATIONS,
        }
    )


@app.post("/api/plan-trip")
def plan_trip():
    payload = request.get_json(silent=True) or {}
    if not payload.get("destination") or not payload.get("source"):
        return jsonify({"error": "Please provide both a starting source and a destination."}), 400

    result = generate_itinerary_with_gemini(payload)
    return jsonify(result)


@app.post("/api/agent-chat")
def agent_chat():
    payload = request.get_json(silent=True) or {}
    itinerary = payload.get("itinerary") or {}
    message = (payload.get("message") or "").strip()
    history = payload.get("history") or []

    if not message:
        return jsonify({"error": "Message cannot be empty."}), 400

    result = chat_with_travel_agent(itinerary, message, history)
    return jsonify(result)


@app.get("/")
def serve_index():
    index_file = STATIC_DIR / "index.html"
    if index_file.is_file():
        return send_from_directory(STATIC_DIR, "index.html")
    return jsonify({"status": "ok", "message": "AI Travel Agent Planner API running."})


@app.get("/<path:path>")
def serve_spa(path: str):
    if path.startswith("api/"):
        return jsonify({"error": "API endpoint not found."}), 404

    candidate = (STATIC_DIR / path).resolve()
    if STATIC_DIR.exists() and str(candidate).startswith(str(STATIC_DIR.resolve())) and candidate.is_file():
        return send_from_directory(STATIC_DIR, path)

    index_file = STATIC_DIR / "index.html"
    if index_file.is_file():
        return send_from_directory(STATIC_DIR, "index.html")
    return jsonify({"error": "Not found."}), 404


if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    debug = os.getenv("FLASK_DEBUG", "false").lower() == "true"
    app.run(host="0.0.0.0", port=port, debug=debug)
