---
name: plan-trip
description: Generate a complete AI Travel Agent Planner itinerary JSON from user trip details.
---

Create a complete, stateless itinerary for **AI Travel Agent Planner** using the following inputs:

- **Source:** `{{source}}`
- **Destination:** `{{destination}}`
- **Dates:** `{{startDate}}` to `{{endDate}}`
- **Travel Time & Pace:** `{{travelTime}}`
- **Budget & Currency:** `{{budget}} {{currency}}`
- **Travellers:** `{{travellers}}`
- **Hotel Preference:** `{{hotelPreference}}`
- **Food Preference:** `{{foodPreference}}`
- **Interests:** `{{interests}}`
- **Extra Trip Details:** `{{tripDetails}}`

Return strict JSON conforming to `.apm/skills/ai-travel-agent-planner/references/itinerary-format.md` and verify no API keys or secrets appear in the output.
