import json
import os
import re
from google import genai
from google.genai import types
from demo_data import build_demo_itinerary


def _extract_json(text: str) -> dict:
    cleaned = (text or "").strip()
    fence_match = re.search(r"```(?:json)?\s*([\s\S]*?)```", cleaned)
    if fence_match:
        cleaned = fence_match.group(1).strip()
    return json.loads(cleaned)


def _normalize_itinerary(raw: dict, fallback: dict) -> dict:
    """Merge Gemini output safely with fallback defaults so UI fields are guaranteed."""
    merged = dict(fallback)
    for key in [
        "summary",
        "transportPlan",
        "budgetBreakdown",
        "hotelRecommendations",
        "foodRecommendations",
        "days",
        "packingAndTips",
    ]:
        if raw.get(key):
            merged[key] = raw[key]
    if isinstance(raw.get("overview"), dict):
        merged["overview"] = {**fallback["overview"], **raw["overview"]}
    return merged


def generate_itinerary_with_gemini(payload: dict) -> dict:
    fallback = build_demo_itinerary(payload)
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    use_demo_only = bool(payload.get("useDemoOnly", False))

    if use_demo_only or not api_key:
        return {
            "itinerary": fallback,
            "generationMode": "demo",
            "modelUsed": "demo-curated-engine",
            "notice": "Generated with curated AI Travel Agent Planner demo engine.",
        }

    prompt = f"""
You are "AI Travel Agent Planner", an expert luxury & practical AI travel planner agent.
Create a realistic, detailed, well-paced itinerary in STRICT JSON matching the exact schema below.

User Trip Inputs:
- Source: {fallback['overview']['source']}
- Destination: {fallback['overview']['destination']}
- Start Date: {fallback['overview']['startDate']}
- End Date: {fallback['overview']['endDate']}
- Duration Days: {fallback['overview']['durationDays']}
- Travel Time & Pace: {fallback['overview']['travelTime']}
- Total Budget: {fallback['overview']['budget']} {fallback['overview']['currency']}
- Number of Travellers: {fallback['overview']['travellers']}
- Hotel Preference: {fallback['overview']['hotelPreference']}
- Food Preference: {fallback['overview']['foodPreference']}
- Interests: {', '.join(fallback['overview']['interests'])}
- Additional Trip Details: {payload.get('tripDetails') or 'None'}

Return ONLY valid JSON with these exact top-level keys:
{{
  "summary": "string (2-3 engaging sentences referencing source, destination, budget, food & hotel preference)",
  "transportPlan": {{
    "recommendedMode": "string",
    "scheduleNote": "string",
    "localTransitTip": "string"
  }},
  "budgetBreakdown": [
    {{"category": "Accommodation", "amount": number, "share": number}},
    {{"category": "Transport & Transit", "amount": number, "share": number}},
    {{"category": "Food & Dining", "amount": number, "share": number}},
    {{"category": "Activities & Entry", "amount": number, "share": number}},
    {{"category": "Smart Buffer", "amount": number, "share": number}}
  ],
  "hotelRecommendations": [
    {{"name": "string", "tier": "Luxury|Boutique|Budget", "area": "string", "pricePerNight": number, "rating": number, "why": "string"}}
  ],
  "foodRecommendations": [
    {{"name": "string", "cuisine": "string", "specialty": "string", "priceRange": "$|$$|$$$"}}
  ],
  "days": [
    {{
      "day": 1,
      "date": "YYYY-MM-DD",
      "title": "string",
      "estimatedCost": number,
      "activities": [
        {{"time": "09:00 AM", "title": "string", "description": "string", "category": "string"}}
      ]
    }}
  ],
  "packingAndTips": ["string", "string", "string", "string"]
}}
Ensure `days` has exactly {fallback['overview']['durationDays']} day entries starting on {fallback['overview']['startDate']}, `budgetBreakdown` amounts sum approximately to {fallback['overview']['budget']}, and every hotel and food item strictly honors '{fallback['overview']['hotelPreference']}' and '{fallback['overview']['foodPreference']}'.
""".strip()

    last_error = None
    for model_name in ["gemini-3.5-flash-lite", "gemini-2.5-flash", "gemini-2.0-flash"]:
        try:
            client = genai.Client(api_key=api_key)
            response = client.models.generate_content(
                model=model_name,
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_mime_type="application/json",
                    temperature=0.7,
                ),
            )
            parsed = _extract_json(response.text)
            normalized = _normalize_itinerary(parsed, fallback)
            return {
                "itinerary": normalized,
                "generationMode": "gemini",
                "modelUsed": model_name,
                "notice": f"Live itinerary crafted by Gemini ({model_name}).",
            }
        except Exception as exc:
            last_error = str(exc)

    return {
        "itinerary": fallback,
        "generationMode": "demo",
        "modelUsed": "demo-curated-engine",
        "notice": f"Gemini live call unavailable ({last_error[:120] if last_error else 'offline'}); loaded rich demo itinerary instead.",
    }


def chat_with_travel_agent(itinerary: dict, message: str, history: list) -> dict:
    api_key = os.getenv("GEMINI_API_KEY", "").strip()
    overview = itinerary.get("overview", {})
    dest = overview.get("destination", "your destination")
    budget = overview.get("budget", "")
    currency = overview.get("currency", "USD")
    food = overview.get("foodPreference", "local dining")
    hotel = overview.get("hotelPreference", "boutique hotel")

    if api_key:
        context_prompt = (
            f"You are AI Travel Agent Planner's personal concierge.\n"
            f"Active Trip Summary:\n"
            f"- Route: {overview.get('source')} -> {dest}\n"
            f"- Dates: {overview.get('startDate')} to {overview.get('endDate')} ({overview.get('durationDays')} days)\n"
            f"- Budget: {budget} {currency} for {overview.get('travellers')} travellers\n"
            f"- Hotel Pref: {hotel} | Food Pref: {food}\n"
            f"- Interests: {', '.join(overview.get('interests', []))}\n"
            f"Recent chat history: {json.dumps(history[-6:])}\n"
            f"User question: {message}\n"
            f"Give a concise, helpful, actionable answer (bullet points welcome) tailored to this trip."
        )
        for model_name in ["gemini-3.5-flash-lite", "gemini-2.5-flash", "gemini-2.0-flash"]:
            try:
                client = genai.Client(api_key=api_key)
                response = client.models.generate_content(
                    model=model_name,
                    contents=context_prompt,
                )
                reply = (response.text or "").strip()
                if reply:
                    return {"reply": reply, "mode": "gemini", "modelUsed": model_name}
            except Exception:
                continue

    # Demo smart fallback response
    msg_lower = message.lower()
    if "food" in msg_lower or "eat" in msg_lower or "restaurant" in msg_lower:
        foods = itinerary.get("foodRecommendations", [])
        picks = ", ".join(f"{f['name']} ({f['specialty']})" for f in foods[:3])
        reply = (
            f"For your **{food}** preference in **{dest}**, I recommend: {picks}. "
            f"You can also allocate ~18% of your {budget} {currency} budget comfortably to dining without stretching your stay costs."
        )
    elif "hotel" in msg_lower or "stay" in msg_lower:
        hotels = itinerary.get("hotelRecommendations", [])
        picks = "; ".join(f"{h['name']} ({h['area']}, ~{h['pricePerNight']}/night)" for h in hotels[:3])
        reply = (
            f"Based on your **{hotel}** preference in **{dest}**, top picks are: {picks}. "
            f"Booking 3–4 weeks ahead usually unlocks refundable rates within your target budget."
        )
    elif "budget" in msg_lower or "cost" in msg_lower or "cheap" in msg_lower:
        reply = (
            f"Your {budget} {currency} budget is balanced at 36% stays, 26% transit, 18% food, 12% activities, and an 8% buffer. "
            f"To trim ~15%, shift from peak-hour transfers to regional rail/express shuttles and pick centrally located {hotel} options."
        )
    else:
        reply = (
            f"Great question for your **{dest}** trip ({overview.get('startDate')} to {overview.get('endDate')})! "
            f"With {overview.get('travellers')} traveller(s) and a focus on {', '.join(overview.get('interests', ['exploring'])[:2])}, "
            f"I suggest keeping mornings for flagship sights before 10:00 AM and reserving evenings for {food} experiences."
        )

    return {"reply": reply, "mode": "demo", "modelUsed": "demo-concierge"}
