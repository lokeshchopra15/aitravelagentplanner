# AI Travel Agent Planner

AI Travel Agent Planner turns a set of simple trip preferences into a **complete, day-by-day travel itinerary**, complete with route & pace alignment, budget breakdowns, curated hotel and dining recommendations, packing checklists, and an interactive **Ask AI Travel Agent** concierge. Every plan runs **stateless with zero database and no login required**, powered by **React (Vite)**, **Python Flask**, and **Google Gemini AI** with curated demo data built in.

<details>
<summary><strong>Table of Contents</strong></summary>

- [Key Benefits](#key-benefits)
- [Artifact Overview](#artifact-overview)
- [How It Works](#how-it-works)
- [Why This Project Exists](#why-this-project-exists)
- [Features](#features)
- [Prerequisites](#prerequisites)
- [Installation and Local Setup](#installation-and-local-setup)
  - [API Endpoints and Architecture](#api-endpoints-and-architecture)
- [Usage](#usage)
  - [Inputs, Parameters and Outputs](#inputs-parameters-and-outputs)
  - [Example Output](#example-output)
  - [Exporting and Printing Your Plan](#exporting-and-printing-your-plan)
- [Results and Demo Evidence](#results-and-demo-evidence)
- [Compatibility](#compatibility)
- [Safety, Privacy and Limitations](#safety-privacy-and-limitations)
- [Repository Structure](#repository-structure)
- [Project Metadata](#project-metadata)
- [Development, Contributing and Feedback](#development-contributing-and-feedback)

</details>

---

## Key Benefits

Comparison between planning a multi-day trip manually across multiple tabs and using **AI Travel Agent Planner**:

| Measure | Manual Trip Planning | AI Travel Agent Planner | Advantage |
|---|---|---|---|
| Planning workflow across route, stays, food & budget | Multiple spreadsheets, maps & hotel tabs | Single unified intake form + 1-click presets | **All-in-one studio** |
| Budget allocation across stay, transit, dining & activities | Manual math per currency | Automatic 5-category split & daily estimates | **Instant budget balance** |
| Follow-up itinerary adjustments | Re-research from scratch | Live **Ask AI Travel Agent** concierge chat | **Real-time Q&A** |
| Sign-up & privacy friction | Account creation & saved profiles | Zero database & no login required | **100% stateless** |

- **Faster trip drafting:** generates a structured multi-day itinerary from source, destination, dates, budget, and preferences in seconds.
- **Tailored stays & dining:** matches hotel tiers (`Luxury`, `Boutique`, `Budget`, `Heritage Stay / Ryokan`, `Eco-Villa`) and food spots directly to your stated preferences.
- **Interactive refinement:** ask follow-up questions about hidden gems, budget cuts, local breakfast spots, or packing checklists right beside your itinerary.
- **Resilient demo fallback:** works immediately with 4 curated sample trips and an offline demo engine even when running without live Gemini calls.

---

## Artifact Overview

<details>
<summary>Show project details (name, type, version, status, audience, stack…)</summary>

| Field | Value |
|---|---|
| **Project name** | AI Travel Agent Planner |
| **Project type** | Full-stack AI web application: React (Vite) frontend + Python Flask REST API |
| **Identifier** | `ai-travel-agent-planner` |
| **Version** | `1.0.0` |
| **Status** | Active (Demo & Live Gemini release) |
| **Intended audience** | Solo travellers, families, couples, and group planners seeking fast structured itineraries |
| **Industry** | Travel & Hospitality / Consumer AI |
| **Primary capability** | Generative AI Itinerary Planning & Conversational Concierge |
| **Sub-capability** | Multi-currency Budget Allocation, Stay & Dining Matching |
| **Authentication & storage** | No login required • No database (fully stateless) |
| **Supported AI model** | Google Gemini (`gemini-3.5-flash-lite` primary via `google-genai`, with fallback chain) |
| **Frontend / Backend** | React 19 + Vite 6 + Lucide Icons / Python 3.13 + Flask 3 + Flask-CORS |

</details>

---

## How It Works

![AI Travel Agent Planner Northeast Hill Station Hero](frontend/public/hero-northeast-hills.jpg)

1. **Choose a preset or enter custom details:** start by clicking one of the **4 Quick-Fill Demo Trips** (or any **Explore Demo Destinations** card), or fill out your own route, dates, budget, stay, and dining details.
2. **Capture full trip preferences:** the intake studio collects:
   - **Source** & **Destination**,
   - **Start Date** & **End Date** (auto-calculating trip length),
   - **Travel Time & Pace** (e.g., *Morning Flight • Balanced Pace*, *Early Morning Rail • Scenic Pace*),
   - **Number of Travellers** (1–20), **Total Budget** & **Currency** (`USD`, `INR`, `EUR`, `GBP`, `JPY`, `AUD`, `CAD`),
   - **Hotel Preference**, **Food Preference**, **Interests**, and **Extra Trip Details**.
3. **Choose generation mode:**
   - **Generate AI Itinerary:** posts your trip payload to `POST /api/plan-trip`, invoking Google Gemini (`gemini-3.5-flash-lite`) with strict JSON schema guidance.
   - **Preview Demo Plan:** builds an instant deterministic plan via `build_demo_itinerary` in `backend/demo_data.py` using your exact dates, currency, and preferences.
4. **Normalize & validate structure:** `backend/gemini_service.py` extracts JSON from Gemini and safely merges it with fallback defaults (`_normalize_itinerary`) so every UI tab is guaranteed valid fields.
5. **Explore the 3-tab itinerary workspace:**
   - **Day-by-Day:** morning, afternoon, and evening schedule cards with estimated daily cost and a Smart Agent Checklist.
   - **Budget & Transit:** animated 5-category allocation bars (*Accommodation 36%, Transport 26%, Food 18%, Activities 12%, Smart Buffer 8%*) plus recommended mode and local transit tips.
   - **Hotels & Food:** curated stay options with nightly rates and ratings alongside cuisine-matched dining picks.
6. **Ask the AI Travel Agent:** use the sticky **Ask AI Travel Agent** concierge panel (`POST /api/agent-chat`) beside your itinerary to ask custom questions or click quick-prompt chips.
7. **Export & print:** copy a clean plain-text summary to your clipboard (`Copy Plan`) or print/save as PDF (`Print / PDF`) with print-optimized CSS hiding navigation and forms.

---

## Why This Project Exists

Planning a trip usually means juggling dozens of browser tabs—maps, flight schedules, hotel aggregators, food blogs, and rough budget notes—often behind mandatory sign-up walls. The result is:

- fragmented plans across notes and bookmarks,
- mismatched daily pacing and unrealistic travel times,
- hidden budget overruns across accommodation and local transit,
- dietary and stay preferences overlooked when copying generic itineraries,
- unnecessary account logins and personal data storage for simple trip brainstorming.

**AI Travel Agent Planner** is designed for **clean, immediate, privacy-first trip planning**:

1. **Zero database, zero login:** nothing is persisted server-side; users plan freely without creating accounts.
2. **Backend-protected API key:** the Gemini API key lives strictly in `backend/.env` and is never exposed in frontend browser bundles.
3. **Strict schema normalization:** Gemini responses are parsed and normalized against fallback structures so missing keys never break the UI.
4. **Always-ready demo data:** 4 curated trip presets and 4 showcase destinations are served from `backend/demo_data.py` (with `frontend/src/data/fallbackDemo.js` client defaults) for instant exploration.
5. **Dark & Light theme experience:** defaults to an atmospheric dark mode with smooth CSS animations, glassmorphic cards, and a 1-click theme toggle.

---

## Features

- **Full-cover Northeast Himalayan hero section:**
  - edge-to-edge twilight hill station artwork (`frontend/public/hero-northeast-hills.jpg`) with Ken Burns motion, layered gradients, floating location tag, and frosted glass feature cards;
  - **Dark Mode & Light Mode** switcher in the sticky top bar with smooth CSS transitions.
- **Quick-fill demo presets & destination explorer:**
  - 4 clickable sample trips (*Kyoto & Tokyo Heritage Trail*, *Ubud & Uluwatu Island Escape*, *Swiss Alps Scenic Rail Journey*, *Royal Rajasthan Palaces & Lakes*);
  - 4 destination cards (*Kyoto*, *Amalfi Coast*, *Ubud*, *Zermatt*) with best travel seasons and average daily budgets.
- **Comprehensive 3-block trip intake form (`TripIntakeForm.jsx`):**
  - **Route, Dates & Travel Time:** Source, Destination, Travel Time & Pace selector, Start/End dates with live day counter, Traveller stepper (`1–20`).
  - **Budget & Hotel Preference:** Currency selector + numeric budget input, selectable hotel chips + custom text input.
  - **Food, Interests & Trip Details:** Dietary/cuisine chips + custom input, multi-select interest chips (`Culture & History`, `Food & Culinary`, `Nature & Scenic`, `Adventure`, `Relaxation & Wellness`, `Shopping`, `Photography`, `Nightlife`), and freeform special requests.
- **Interactive itinerary workspace (`ItineraryView.jsx`):**
  - **Day-by-Day Plan:** staggered animated cards with time slots, category tags, daily cost estimates, and a Smart Agent Checklist.
  - **Budget & Transit:** animated percentage progress bars and route/local transit recommendations.
  - **Hotels & Food:** preference-ordered stay recommendations with ratings and nightly rates, plus matched restaurants.
- **Sticky Ask AI Travel Agent concierge:**
  - live Q&A scoped to the active itinerary (`POST /api/agent-chat`) with quick prompts (*Suggest 2 hidden gems*, *How to save 15%?*, *Best local breakfast?*, *Packing checklist*) and smart demo fallback if offline.
- **Copy & Print/PDF export:**
  - 1-click plain-text itinerary clipboard copy and clean `@media print` stylesheet.

---

## Prerequisites

| Requirement | Version / notes |
|---|---|
| Python | 3.13+ (tested with `3.13.3` in `backend/venv`) |
| Node.js & npm | Node `v20.13.1+` and npm `10.8.0+` |
| Google Gemini API Key | Configured in `backend/.env` as `GEMINI_API_KEY` (optional if using Demo Preview mode only) |

---

## Installation and Local Setup

Clone or open the workspace root (`c:\travel`) and install dependencies for both the Flask backend and React frontend.

1. **Backend setup (Python Flask):**

```powershell
cd c:\travel\backend
python -m venv venv
.\venv\Scripts\pip.exe install -r requirements.txt
```

2. **Configure environment (`backend/.env`):**

```env
GEMINI_API_KEY=<your-gemini-api-key>
PORT=5000
```

3. **Frontend setup (React + Vite):**

```powershell
cd c:\travel\frontend
npm install
```

4. **Run both servers locally:**

```powershell
# Terminal 1 — Python Flask API (http://127.0.0.1:5000)
cd c:\travel\backend
.\venv\Scripts\python.exe app.py

# Terminal 2 — React Vite Dev Server (http://localhost:5173)
cd c:\travel\frontend
npm run dev
```

### API Endpoints and Architecture

<details>
<summary>Show backend endpoints and Vite proxy configuration</summary>

| Component | Endpoint / Path | Purpose |
|---|---|---|
| Health Check | `GET /api/health` | Reports API status, stateless/no-login mode, and whether `GEMINI_API_KEY` is configured |
| Demo Data | `GET /api/demo-data` | Returns `DEMO_PRESETS` and `DEMO_SHOWCASE_DESTINATIONS` from `backend/demo_data.py` |
| Trip Planner | `POST /api/plan-trip` | Generates structured itinerary JSON via Gemini (`gemini-3.5-flash-lite`) or demo fallback |
| AI Concierge | `POST /api/agent-chat` | Answers follow-up user questions using active itinerary context and recent chat history |
| Dev Proxy | `frontend/vite.config.js` | Proxies `/api/*` requests from `http://localhost:5173` to `http://127.0.0.1:5000` |

</details>

---

## Usage

Open `http://localhost:5173` in your browser—no sign-up or login screen is shown.

| Action | How to trigger in the UI | Outcome |
|---|---|---|
| Load a curated sample | Click any card under **Quick-Fill Demo Trips** | Populates all form fields and loads its itinerary immediately |
| Generate a live AI plan | Fill your details and click **Generate AI Itinerary** | Calls Gemini via Flask and scrolls to your personalized itinerary |
| Preview offline demo plan | Click **Preview Demo Plan** | Builds a tailored plan instantly using the local demo engine |
| Ask follow-up questions | Type in **Ask AI Travel Agent** (or click a quick chip) | Returns trip-specific advice on food, stays, budget, or packing |
| Switch Dark / Light mode | Click **Light Mode / Dark Mode** in the header | Smoothly switches the entire UI color theme |

> [!NOTE]
> Try asking the **Ask AI Travel Agent** panel natural follow-ups once your plan is generated, for example:
>
> - *Suggest 2 hidden gems near our hotel for Day 2 afternoon.*
> - *How can I save 15% on accommodation and transit for 3 travellers?*
> - *What should I pack for these dates and weather?*

### Inputs, Parameters and Outputs

<details>
<summary>Show inputs, parameters (presets, preferences, API options) and outputs</summary>

| | Item | Details |
|---|---|---|
| **Inputs** | Route & Timing (required) | `source`, `destination`, `startDate`, `endDate`, `travelTime`, `travellers` (`1–20`) |
| | Budget & Stays | `budget`, `currency` (`USD`, `INR`, `EUR`, `GBP`, `JPY`, `AUD`, `CAD`), `hotelPreference` |
| | Taste & Requests | `foodPreference`, `interests` (multi-select array), `tripDetails` (freeform notes) |
| **Parameters** | `useDemoOnly` (boolean) | When `true`, bypasses Gemini and runs `build_demo_itinerary` directly |
| | `GEMINI_API_KEY` | Loaded server-side from `backend/.env` via `python-dotenv` |
| **Outputs** | `POST /api/plan-trip` JSON | Returns `itinerary` (`tripId`, `summary`, `overview`, `transportPlan`, `budgetBreakdown`, `hotelRecommendations`, `foodRecommendations`, `days`, `packingAndTips`), `generationMode`, `modelUsed`, and `notice` |
| | `POST /api/agent-chat` JSON | Returns `{ reply, mode, modelUsed }` tailored to the active trip |

</details>

### Example Output

Below is an abbreviated sample of the JSON payload returned by `POST /api/plan-trip` and rendered in `ItineraryView.jsx`.

<details>
<summary>Show example itinerary response (abbreviated)</summary>

```json
{
  "generationMode": "gemini",
  "modelUsed": "gemini-3.5-flash-lite",
  "notice": "Live itinerary crafted by Gemini (gemini-3.5-flash-lite).",
  "itinerary": {
    "tripId": "ATP-A1B2C3",
    "brand": "AI Travel Agent Planner",
    "overview": {
      "source": "Mumbai, India",
      "destination": "Goa, India",
      "startDate": "2026-12-20",
      "endDate": "2026-12-22",
      "durationDays": 3,
      "travellers": 2,
      "budget": 900,
      "currency": "USD",
      "hotelPreference": "Boutique Hotel",
      "foodPreference": "Vegetarian-Friendly"
    },
    "budgetBreakdown": [
      { "category": "Accommodation", "amount": 324, "share": 36 },
      { "category": "Transport & Transit", "amount": 234, "share": 26 },
      { "category": "Food & Dining", "amount": 162, "share": 18 },
      { "category": "Activities & Entry", "amount": 108, "share": 12 },
      { "category": "Smart Buffer", "amount": 72, "share": 8 }
    ],
    "days": [
      {
        "day": 1,
        "date": "2026-12-20",
        "title": "Arrival from Mumbai, India & Heritage Quarter",
        "estimatedCost": 300,
        "activities": [
          {
            "time": "08:30 AM",
            "title": "Depart Mumbai → Arrive Goa",
            "description": "Morning flight transfer and check-in to your boutique stay.",
            "category": "Transit"
          }
        ]
      }
    ]
  }
}
```

</details>

### Exporting and Printing Your Plan

1. Review your generated itinerary across **Day-by-Day**, **Budget & Transit**, and **Hotels & Food**.
2. Click **Copy Plan** in the itinerary header to copy a formatted plain-text summary (including route, dates, budget, and daily activities) to your clipboard.
3. Click **Print / PDF** to open your browser's print dialog—built-in `@media print` rules automatically hide navigation bars, forms, and chat controls so only your clean itinerary prints.

| Export option | Behavior | Included sections |
|---|---|---|
| `Copy Plan` | Copies formatted plain text via `navigator.clipboard` | Route, dates, travellers, budget, hotel & food preferences, summary, daily activities |
| `Print / PDF` | Triggers `window.print()` with print-only CSS | Itinerary hero summary and active itinerary tab content |

---

## Results and Demo Evidence

| Evidence | Location / Verification |
|---|---|
| Production frontend build | `cd frontend && npm run build` (`vite build` succeeded cleanly) |
| Live health check (`GET /api/health`) | Verified `status: ok`, `geminiConfigured: true`, `database: none (stateless)`, `auth: none (no login required)` |
| Demo data endpoint (`GET /api/demo-data`) | Verified `4` presets and `4` showcase destinations served from [backend/demo_data.py](backend/demo_data.py) |
| Live Gemini itinerary (`POST /api/plan-trip`) | Verified 3-day itinerary generated via `gemini-3.5-flash-lite` |
| Live AI Concierge (`POST /api/agent-chat`) | Verified contextual Q&A response via `gemini-3.5-flash-lite` through Vite proxy |
| Hero artwork asset | Custom 16:9 Northeast Himalayan hill town image at [frontend/public/hero-northeast-hills.jpg](frontend/public/hero-northeast-hills.jpg) |

---

## Compatibility

| Capability | Dark Mode | Light Mode | Offline / Demo Fallback |
|---|---|---|---|
| Trip Intake Form & Presets | ✓ | ✓ | ✓ |
| Day-by-Day, Budget & Stays Views | ✓ | ✓ | ✓ |
| Ask AI Travel Agent Concierge | ✓ | ✓ | ✓ (rule-based fallback) |
| Responsive Desktop, Tablet & Mobile | ✓ | ✓ | ✓ |

---

## Safety, Privacy and Limitations

| Area | Details |
|---|---|
| No login & zero database | The application stores no user accounts, cookies, or trip records in any database; all trip state lives only in browser memory for the current session. |
| API key isolation | `GEMINI_API_KEY` is stored exclusively in `backend/.env` and read by Flask on the server; never commit `.env` files to public repositories. |
| Responsible AI & fallback | Generated hotel prices, travel times, and activity schedules are planning estimates; if the Gemini API is unreachable or rate-limited, the app automatically falls back to curated demo output and notifies the user via the status banner. |
| Limitations | • Generated plans are not live booking reservations.<br>• Demo fallback profiles currently have rich city-specific presets for Kyoto/Tokyo, Bali, Switzerland, and Rajasthan, and template-generated schedules for arbitrary destinations.<br>• Automated headless Chrome DevTools inspection was unavailable in the build environment; verification was performed via `vite build` and HTTP API checks. |

---

## Repository Structure

<details>
<summary>Show repository tree</summary>

```text
travel/
├── .apm/
│   ├── agents/
│   │   └── travel-concierge.agent.md           # Travel Concierge specialist agent
│   ├── hooks/
│   │   ├── travel-plan-quality-gate.json       # PostToolUse secret-guard hook definition
│   │   └── scripts/
│   │       └── travel_gate_hook.py             # Scans written files for leaked API keys/secrets
│   ├── prompts/
│   │   ├── plan-trip.prompt.md                 # Reusable trip-planning prompt
│   │   └── customize-budget.prompt.md          # Budget & stay rebalancing prompt
│   └── skills/
│       └── ai-travel-agent-planner/
│           ├── SKILL.md                        # Skill contract and workflow
│           ├── assets/
│           │   └── travel-preferences-template.yaml
│           ├── references/
│           │   └── itinerary-format.md         # Normalized itinerary JSON schema
│           └── scripts/
│               └── validate_itinerary.py       # Validates itinerary schema & secret safety
├── .github/
│   └── workflows/
│       └── ci-cd.yml                           # GitHub Actions CI/CD (tests, Vite build, Render hook)
├── backend/
│   ├── .env                                    # Local GEMINI_API_KEY and PORT=5000 (gitignored)
│   ├── .env.example                            # Safe environment template
│   ├── app.py                                  # Flask server (/api/* + production SPA static serving)
│   ├── demo_data.py                            # 4 demo trip presets, 4 destination cards, build_demo_itinerary()
│   ├── gemini_service.py                       # Gemini client integration, JSON normalization, AI concierge chat
│   ├── requirements.txt                        # flask, flask-cors, python-dotenv, google-genai, requests, gunicorn
│   ├── tests/
│   │   └── test_app.py                         # Unittest suite for Flask endpoints & .apm validator
│   └── venv/                                   # Local Python virtual environment (gitignored)
├── frontend/
│   ├── public/
│   │   ├── favicon.svg
│   │   ├── hero-northeast-hills.jpg            # Full-cover Northeast Himalayan hill town twilight artwork
│   │   └── icons.svg
│   ├── src/
│   │   ├── components/
│   │   │   ├── ItineraryView.jsx               # Tabbed itinerary workspace + sticky Ask AI Travel Agent chat
│   │   │   └── TripIntakeForm.jsx              # 3-block trip intake form (route, budget/stays, food/interests)
│   │   ├── data/
│   │   │   └── fallbackDemo.js                 # Option lists (currencies, hotels, food, interests) & local fallback presets
│   │   ├── App.jsx                             # Main app shell, theme toggle, hero, presets, planner & destinations
│   │   ├── index.css                           # Dark/light theme variables, animations, responsive & print styles
│   │   └── main.jsx                            # React root mount
│   ├── .gitignore
│   ├── index.html                              # HTML entry with Fraunces & Plus Jakarta Sans fonts
│   ├── package.json                            # React 19, Vite 6, lucide-react
│   ├── package-lock.json
│   └── vite.config.js                          # Vite config with /api proxy to Flask port 5000
├── .gitignore                                  # Excludes .env, venv, node_modules, dist, logs
├── apm.yml                                     # APM package manifest
├── Dockerfile                                  # Multi-stage Node 20 + Python 3.13 Gunicorn build
├── render.yaml                                 # Render Blueprint specification
└── README.md
```

</details>

---

## Project Metadata

<details>
<summary>Show project metadata (name, stack, version, tags, capabilities)</summary>

| Field | Value |
|---|---|
| Workspace Path | `c:\travel` |
| Name | `ai-travel-agent-planner` |
| Brand Name | **AI Travel Agent Planner** |
| Version | `1.0.0` |
| Frontend Stack | React 19, Vite 6, Lucide React |
| Backend Stack | Python 3.13, Flask 3, Flask-CORS, `google-genai` |
| AI Model | `gemini-3.5-flash-lite` |
| Tags | `ai-travel-planner`, `gemini-api`, `react`, `flask`, `stateless`, `no-database`, `no-login`, `travel-concierge`, `dark-mode` |

</details>

---

## Development, Contributing and Feedback

```powershell
# Start Flask backend on port 5000
cd c:\travel\backend; .\venv\Scripts\python.exe app.py

# Start React frontend on port 5173
cd c:\travel\frontend; npm run dev

# Build production frontend bundle
cd c:\travel\frontend; npm run build
```

- Keep `backend/.env` excluded from version control when sharing or publishing the repository.
- Extend `DEMO_PRESETS` and `DESTINATION_PROFILES` in [backend/demo_data.py](backend/demo_data.py) to add more curated demo destinations without changing any database schema.
- Customize color tokens, animations, and light/dark theme variables directly in [frontend/src/index.css](frontend/src/index.css).
