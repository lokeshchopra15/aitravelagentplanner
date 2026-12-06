---
name: ai-travel-agent-planner
description: Generate complete, stateless, day-by-day travel itineraries, budget splits, hotel and food matches, and concierge recommendations from trip inputs.
---

# AI Travel Agent Planner Skill

Use this skill when designing, generating, or refining a travel plan for **AI Travel Agent Planner** (`backend/gemini_service.py` and `backend/demo_data.py`).

## Workflow

1. **Collect Trip Inputs**:
   - Required: `source`, `destination`, `startDate`, `endDate`.
   - Preferences: `travelTime`, `budget`, `currency`, `hotelPreference`, `foodPreference`, `travellers`, `interests`, `tripDetails`.
2. **Respect Architecture Constraints**:
   - **No database**: keep all planning stateless in memory / JSON payloads.
   - **No login required**: never introduce auth gates or user account requirements.
   - **Secret safety**: read `GEMINI_API_KEY` solely from `backend/.env` on the server; never expose keys in client bundles or generated itineraries.
3. **Generate Structured Itinerary**:
   - Follow the exact schema in `references/itinerary-format.md` and allocation defaults in `assets/travel-preferences-template.yaml`.
   - Ensure `days` matches the exact number of days between `startDate` and `endDate` (clamped 1–12 days in demo mode).
   - Ensure every hotel and dining recommendation explicitly aligns with `hotelPreference` and `foodPreference`.
4. **Validate Output**:
   - Run `python .apm/skills/ai-travel-agent-planner/scripts/validate_itinerary.py <itinerary.json>` before shipping changes or demo exports.
