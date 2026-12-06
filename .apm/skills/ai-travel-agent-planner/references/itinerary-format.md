# AI Travel Agent Planner — Itinerary Schema Reference

Every response from `POST /api/plan-trip` returns a normalized JSON object matching the UI contract in `frontend/src/components/ItineraryView.jsx`:

```json
{
  "tripId": "ATP-XXXXXX",
  "brand": "AI Travel Agent Planner",
  "summary": "2-3 sentence summary referencing source, destination, budget, hotel & food preferences.",
  "overview": {
    "source": "Mumbai, India",
    "destination": "Kyoto & Tokyo, Japan",
    "startDate": "2026-12-18",
    "endDate": "2026-12-23",
    "durationDays": 6,
    "travellers": 2,
    "travelTime": "Morning Flight • Balanced Pace",
    "budget": 3200,
    "currency": "USD",
    "currencySymbol": "$",
    "hotelPreference": "Heritage Stay / Ryokan",
    "foodPreference": "Vegetarian-Friendly",
    "interests": ["Culture & History", "Food & Culinary"]
  },
  "transportPlan": {
    "recommendedMode": "string",
    "scheduleNote": "string",
    "localTransitTip": "string"
  },
  "budgetBreakdown": [
    { "category": "Accommodation", "amount": 1152, "share": 36 },
    { "category": "Transport & Transit", "amount": 832, "share": 26 },
    { "category": "Food & Dining", "amount": 576, "share": 18 },
    { "category": "Activities & Entry", "amount": 384, "share": 12 },
    { "category": "Smart Buffer", "amount": 256, "share": 8 }
  ],
  "hotelRecommendations": [
    { "name": "string", "tier": "Luxury|Boutique|Budget", "area": "string", "pricePerNight": 185, "rating": 4.8, "why": "string" }
  ],
  "foodRecommendations": [
    { "name": "string", "cuisine": "string", "specialty": "string", "priceRange": "$|$$|$$$" }
  ],
  "days": [
    {
      "day": 1,
      "date": "YYYY-MM-DD",
      "title": "string",
      "estimatedCost": 533,
      "activities": [
        { "time": "08:30 AM", "title": "string", "description": "string", "category": "Transit" }
      ]
    }
  ],
  "packingAndTips": ["string"]
}
```
