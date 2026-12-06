from datetime import datetime, timedelta
import hashlib


DEMO_PRESETS = [
    {
        "id": "kyoto-tokyo",
        "title": "Kyoto & Tokyo Heritage Trail",
        "tag": "Culture & Culinary",
        "image": "https://images.unsplash.com/photo-1493976040374-85c8e12f0c0e?auto=format&fit=crop&w=900&q=80",
        "source": "Mumbai, India",
        "destination": "Kyoto & Tokyo, Japan",
        "startDate": "2026-12-18",
        "endDate": "2026-12-23",
        "travelTime": "Morning Flight • Balanced Pace",
        "budget": 3200,
        "currency": "USD",
        "hotelPreference": "Boutique Ryokan & 4-Star City Hotel",
        "foodPreference": "Vegetarian-Friendly & Local Ramen/Matcha",
        "travellers": 2,
        "interests": ["Culture & History", "Food & Culinary", "Nature & Scenic", "Shopping"],
        "tripDetails": "First time in Japan. Would love scenic train rides, peaceful temples at sunrise, and authentic vegetarian-friendly spots.",
    },
    {
        "id": "bali-wellness",
        "title": "Ubud & Uluwatu Island Escape",
        "tag": "Wellness & Beaches",
        "image": "https://images.unsplash.com/photo-1537996194471-e657df975ab4?auto=format&fit=crop&w=900&q=80",
        "source": "Singapore",
        "destination": "Bali, Indonesia",
        "startDate": "2026-12-20",
        "endDate": "2026-12-24",
        "travelTime": "Afternoon Flight • Relaxed Pace",
        "budget": 1800,
        "currency": "USD",
        "hotelPreference": "Eco-Luxury Villa & Resort",
        "foodPreference": "Vegan & Organic Farm-to-Table",
        "travellers": 2,
        "interests": ["Relaxation & Wellness", "Nature & Scenic", "Adventure", "Photography"],
        "tripDetails": "Looking for rice terrace mornings, spa afternoons, waterfall hikes, and sunset cliff views.",
    },
    {
        "id": "swiss-alps",
        "title": "Swiss Alps Scenic Rail Journey",
        "tag": "Alpine & Rail",
        "image": "https://images.unsplash.com/photo-1530122037265-a5f1f91d3b99?auto=format&fit=crop&w=900&q=80",
        "source": "London, UK",
        "destination": "Lucerne & Zermatt, Switzerland",
        "startDate": "2027-01-10",
        "endDate": "2027-01-14",
        "travelTime": "Early Morning Rail • Scenic Pace",
        "budget": 4200,
        "currency": "USD",
        "hotelPreference": "Luxury Alpine Chalet",
        "foodPreference": "Classic Swiss & Fine Dining",
        "travellers": 4,
        "interests": ["Nature & Scenic", "Adventure", "Photography", "Culture & History"],
        "tripDetails": "Family winter trip with panoramic Glacier Express views, snow excursions, and cozy village walks.",
    },
    {
        "id": "jaipur-udaipur",
        "title": "Royal Rajasthan Palaces & Lakes",
        "tag": "Heritage & Luxury",
        "image": "https://images.unsplash.com/photo-1599661046289-e31897846e41?auto=format&fit=crop&w=900&q=80",
        "source": "New Delhi, India",
        "destination": "Jaipur & Udaipur, India",
        "startDate": "2026-12-26",
        "endDate": "2026-12-30",
        "travelTime": "Morning Express • Cultural Pace",
        "budget": 1400,
        "currency": "USD",
        "hotelPreference": "Heritage Haveli & Lakefront Hotel",
        "foodPreference": "Pure Vegetarian & Royal Rajasthani Thali",
        "travellers": 3,
        "interests": ["Culture & History", "Food & Culinary", "Shopping", "Photography"],
        "tripDetails": "Interested in forts, sunset boat rides on Lake Pichola, block-printing markets, and traditional folk evenings.",
    },
]


DEMO_SHOWCASE_DESTINATIONS = [
    {
        "destination": "Kyoto, Japan",
        "country": "Japan",
        "bestTime": "Mar–May & Oct–Dec",
        "avgDailyBudget": "$160 – $320 / person",
        "highlight": "Lantern-lit Gion alleys, bamboo groves, and centuries-old shrines.",
        "image": "https://images.unsplash.com/photo-1493976040374-85c8e12f0c0e?auto=format&fit=crop&w=800&q=80",
    },
    {
        "destination": "Amalfi Coast, Italy",
        "country": "Italy",
        "bestTime": "May–Jun & Sep–Oct",
        "avgDailyBudget": "$210 – $400 / person",
        "highlight": "Cliffside lemon groves, coastal ferries, and Mediterranean trattorias.",
        "image": "https://images.unsplash.com/photo-1533105079780-92b9be482077?auto=format&fit=crop&w=800&q=80",
    },
    {
        "destination": "Ubud, Bali",
        "country": "Indonesia",
        "bestTime": "Apr–Oct",
        "avgDailyBudget": "$90 – $220 / person",
        "highlight": "Emerald rice terraces, holistic spas, and hidden jungle waterfalls.",
        "image": "https://images.unsplash.com/photo-1537996194471-e657df975ab4?auto=format&fit=crop&w=800&q=80",
    },
    {
        "destination": "Zermatt, Switzerland",
        "country": "Switzerland",
        "bestTime": "Dec–Mar & Jul–Sep",
        "avgDailyBudget": "$260 – $500 / person",
        "highlight": "Car-free alpine village framed by the iconic Matterhorn peak.",
        "image": "https://images.unsplash.com/photo-1530122037265-a5f1f91d3b99?auto=format&fit=crop&w=800&q=80",
    },
]


DESTINATION_PROFILES = {
    "kyoto": {
        "hotels": [
            {"name": "Sowaka Heritage Ryokan", "tier": "Luxury", "area": "Gion Higashiyama", "pricePerNight": 290, "rating": 4.9, "why": "Restored 100-year-old sukiya-style inn steps from Yasaka Shrine."},
            {"name": "The Thousand Kyoto", "tier": "Boutique", "area": "Kyoto Station", "pricePerNight": 185, "rating": 4.7, "why": "Minimalist Japanese design with seamless Shinkansen access."},
            {"name": "Piece Hostel Sanjo", "tier": "Budget", "area": "Nakagyo Ward", "pricePerNight": 68, "rating": 4.6, "why": "Warm cedar interiors, quiet private rooms, and central market access."},
        ],
        "foods": [
            {"name": "Shigetsu Zen Shojin Dining", "cuisine": "Buddhist Vegetarian", "specialty": "Seasonal tofu & mountain vegetable kaiseki", "priceRange": "$$"},
            {"name": "Nishiki Market Tasting Lane", "cuisine": "Local Street Food", "specialty": "Matcha warabimochi, yuba skewers, roasted chestnuts", "priceRange": "$"},
            {"name": "Gion Karyo", "cuisine": "Contemporary Kaiseki", "specialty": "Multi-course Kyoto seasonal tasting menu", "priceRange": "$$$"},
        ],
        "sights": [
            ("Fushimi Inari Taisha", "Walk through vermilion torii gates at early morning light before crowds arrive."),
            ("Arashiyama Bamboo Grove & Tenryu-ji", "Stroll towering bamboo paths and UNESCO Zen gardens beside the Katsura River."),
            ("Kiyomizu-dera & Ninenzaka Lanes", "Explore wooden temple terraces and historic merchant streets lined with tea houses."),
            ("Philosopher's Path & Ginkaku-ji", "Follow a peaceful canal walkway connecting serene eastern temples and artisan cafes."),
            ("Gion Evening Cultural Walk", "Dusk stroll through lantern-lit hanamachi streets and Kamogawa riverside dining."),
        ],
    },
    "bali": {
        "hotels": [
            {"name": "Bambu Indah Eco Sanctuary", "tier": "Luxury", "area": "Ubud Sayan Ridge", "pricePerNight": 270, "rating": 4.9, "why": "Handcrafted bamboo pavilions overlooking tropical river valleys."},
            {"name": "Komaneka at Bisma", "tier": "Boutique", "area": "Central Ubud", "pricePerNight": 165, "rating": 4.8, "why": "Infinity pool facing jungle canopy with walkable cafe access."},
            {"name": "Puri Garden Boutique Stay", "tier": "Budget", "area": "Ubud Center", "pricePerNight": 55, "rating": 4.7, "why": "Daily sunrise yoga, lush courtyard pool, and vibrant traveller vibe."},
        ],
        "foods": [
            {"name": "Moksa Plant-Based Permaculture", "cuisine": "Vegan & Organic", "specialty": "Garden-harvested jackfruit rendang and raw cacao tart", "priceRange": "$$"},
            {"name": "Locavore To Go", "cuisine": "Modern Indonesian", "specialty": "Artisanal sambals and locally sourced spice plates", "priceRange": "$$"},
            {"name": "Warung Biah Biah", "cuisine": "Traditional Balinese", "specialty": "Nasi campur tasting platter and fresh coconut", "priceRange": "$"},
        ],
        "sights": [
            ("Tegalalang Rice Terraces", "Early morning ridge walk through emerald subak irrigation terraces."),
            ("Tirta Empul Water Temple", "Observe sacred spring purification courtyards amidst lush tropical hills."),
            ("Tegenungan & Kanto Lampo Waterfalls", "Refreshing cascade hikes with scenic canyon viewpoints."),
            ("Campuhan Ridge & Ubud Art Market", "Golden-hour ridge trail followed by local silverwork and woven crafts."),
            ("Uluwatu Cliff & Kecak Sunset", "Dramatic oceanfront temple cliff walk with traditional sunset performance."),
        ],
    },
    "switzerland": {
        "hotels": [
            {"name": "Cervo Mountain Resort", "tier": "Luxury", "area": "Zermatt", "pricePerNight": 390, "rating": 4.9, "why": "Ski-in alpine suites with Matterhorn views and Nordic spa rituals."},
            {"name": "Hotel Des Balances", "tier": "Boutique", "area": "Lucerne Old Town", "pricePerNight": 240, "rating": 4.8, "why": "Painted historic facade right along the Reuss River and Chapel Bridge."},
            {"name": "Zermatt Youth & Alpine Lodge", "tier": "Budget", "area": "Winkelmatten", "pricePerNight": 95, "rating": 4.6, "why": "Spotless mountain rooms with panoramic peak views and hearty breakfast."},
        ],
        "foods": [
            {"name": "Walliserkanne Zermatt", "cuisine": "Traditional Swiss", "specialty": "Alpine cheese fondue, rösti, and warm spiced cider", "priceRange": "$$"},
            {"name": "Tibits Lucerne", "cuisine": "Vegetarian & Plant-Forward", "specialty": "40+ seasonal Swiss-European hot & cold dishes", "priceRange": "$$"},
            {"name": "Chez Vrony", "cuisine": "Mountain Fine Dining", "specialty": "Organic alpine specialties on a sunny Matterhorn terrace", "priceRange": "$$$"},
        ],
        "sights": [
            ("Chapel Bridge & Lucerne Old Town", "Walk medieval covered wooden bridges and lakeside promenades."),
            ("Mount Pilatus Golden Round Trip", "Steepest cogwheel ascent combined with panoramic Lake Lucerne cruise."),
            ("Glacier Express Scenic Rail", "Panoramic window carriages gliding across Landwasser Viaduct and alpine passes."),
            ("Gornergrat Cogwheel Ridge", "Face-to-face views of the Matterhorn and Monte Rosa glacier fields."),
            ("Zermatt Village & Glacier Paradise", "Car-free timber chalet lanes and high-altitude ice palace viewpoints."),
        ],
    },
}


def _parse_dates(start_str: str, end_str: str):
    try:
        start = datetime.strptime(start_str, "%Y-%m-%d")
    except Exception:
        start = datetime.now() + timedelta(days=14)
    try:
        end = datetime.strptime(end_str, "%Y-%m-%d")
    except Exception:
        end = start + timedelta(days=3)

    if end < start:
        end = start + timedelta(days=3)

    days = (end - start).days + 1
    days = max(1, min(days, 12))
    return start, end, days


def _pick_profile(destination: str):
    dest_lower = destination.lower()
    for key, profile in DESTINATION_PROFILES.items():
        if key in dest_lower:
            return profile
    if any(w in dest_lower for w in ["tokyo", "osaka", "japan"]):
        return DESTINATION_PROFILES["kyoto"]
    if any(w in dest_lower for w in ["ubud", "indonesia"]):
        return DESTINATION_PROFILES["bali"]
    if any(w in dest_lower for w in ["zermatt", "lucerne", "zurich", "alps"]):
        return DESTINATION_PROFILES["switzerland"]

    clean_dest = destination.split(",")[0].strip() or "Destination"
    return {
        "hotels": [
            {"name": f"Grand {clean_dest} Heritage Palace", "tier": "Luxury", "area": "Historic Center", "pricePerNight": 240, "rating": 4.9, "why": f"Flagship sanctuary in the heart of {clean_dest} with curated concierge service."},
            {"name": f"Maison {clean_dest} Boutique", "tier": "Boutique", "area": "Arts & Old Quarter", "pricePerNight": 145, "rating": 4.7, "why": f"Locally designed rooms within easy walking distance of {clean_dest}'s main cafes."},
            {"name": f"{clean_dest} Nomad Stay", "tier": "Budget", "area": "Transit Hub", "pricePerNight": 62, "rating": 4.5, "why": "Clean, bright rooms near transit stations with high-speed Wi-Fi and breakfast."},
        ],
        "foods": [
            {"name": f"{clean_dest} Old Market Bistro", "cuisine": "Local Authentic", "specialty": f"Regional signature platters crafted from {clean_dest} market produce", "priceRange": "$$"},
            {"name": f"Green Leaf {clean_dest}", "cuisine": "Vegetarian & Fresh", "specialty": "Seasonal herb bowls, flatbreads, and local teas", "priceRange": "$"},
            {"name": f"Atelier {clean_dest}", "cuisine": "Chef's Tasting", "specialty": f"Modern interpretation of classic {clean_dest} culinary heritage", "priceRange": "$$$"},
        ],
        "sights": [
            (f"{clean_dest} Old Quarter & Landmark Square", f"Orientation walk through {clean_dest}'s architectural heart and heritage lanes."),
            (f"{clean_dest} Panoramic Overlook & Gardens", "Scenic viewpoint at golden hour paired with botanical park pathways."),
            (f"{clean_dest} Artisan Bazaar & Museum", "Immersive cultural galleries and handcrafted local market stalls."),
            (f"{clean_dest} Waterfront / Valley Excursion", "Relaxed half-day nature and scenic transit loop outside the bustle."),
            (f"{clean_dest} Sunset Promenade & Cultural Quarter", "Evening promenade with live local music and signature dining."),
        ],
    }


def _currency_symbol(currency: str) -> str:
    return {
        "USD": "$",
        "EUR": "€",
        "GBP": "£",
        "INR": "₹",
        "JPY": "¥",
        "AUD": "A$",
        "CAD": "C$",
    }.get((currency or "USD").upper(), "$")


def build_demo_itinerary(payload: dict) -> dict:
    source = (payload.get("source") or "Your City").strip()
    destination = (payload.get("destination") or "Kyoto, Japan").strip()
    start_str = payload.get("startDate") or ""
    end_str = payload.get("endDate") or ""
    travel_time = (payload.get("travelTime") or "Morning Departure • Balanced Pace").strip()
    currency = (payload.get("currency") or "USD").upper()
    sym = _currency_symbol(currency)

    try:
        budget = float(payload.get("budget") or 2000)
    except (TypeError, ValueError):
        budget = 2000.0
    budget = max(100.0, budget)

    try:
        travellers = int(payload.get("travellers") or 2)
    except (TypeError, ValueError):
        travellers = 2
    travellers = max(1, min(travellers, 20))

    hotel_pref = (payload.get("hotelPreference") or "Boutique Hotel").strip()
    food_pref = (payload.get("foodPreference") or "Local & Vegetarian-Friendly").strip()
    interests = payload.get("interests") or ["Culture & History", "Food & Culinary"]
    if isinstance(interests, str):
        interests = [i.strip() for i in interests.split(",") if i.strip()]
    trip_details = (payload.get("tripDetails") or "").strip()

    start_dt, end_dt, num_days = _parse_dates(start_str, end_str)
    profile = _pick_profile(destination)

    # Budget allocation percentages
    alloc_stay = round(budget * 0.36)
    alloc_transport = round(budget * 0.26)
    alloc_food = round(budget * 0.18)
    alloc_activities = round(budget * 0.12)
    alloc_buffer = max(0, round(budget - (alloc_stay + alloc_transport + alloc_food + alloc_activities)))

    # Order hotels so preferred tier comes first
    pref_lower = hotel_pref.lower()
    hotels = list(profile["hotels"])
    hotels.sort(
        key=lambda h: 0
        if (h["tier"].lower() in pref_lower or ("budget" in pref_lower and h["tier"] == "Budget") or ("lux" in pref_lower and h["tier"] == "Luxury"))
        else 1
    )

    sights = profile["sights"]
    foods = profile["foods"]
    interest_cycle = interests if interests else ["Culture & History", "Food & Culinary", "Nature & Scenic"]

    day_plans = []
    per_day_est = round(budget / num_days)
    for idx in range(num_days):
        cur_date = (start_dt + timedelta(days=idx)).strftime("%Y-%m-%d")
        sight_title, sight_desc = sights[idx % len(sights)]
        next_sight_title, next_sight_desc = sights[(idx + 1) % len(sights)]
        food_spot = foods[idx % len(foods)]
        focus_interest = interest_cycle[idx % len(interest_cycle)]

        if idx == 0:
            day_title = f"Arrival from {source} & {sight_title}"
            morning = {
                "time": "08:30 AM" if "morning" in travel_time.lower() else "10:30 AM",
                "title": f"Depart {source} → Arrive {destination}",
                "description": f"Travel aligned with your '{travel_time}' preference. Smooth transfer to {hotels[0]['name']} ({hotels[0]['area']}) for luggage drop & refresh.",
                "category": "Transit",
            }
        elif idx == num_days - 1:
            day_title = f"Farewell {focus_interest} & Return to {source}"
            morning = {
                "time": "09:00 AM",
                "title": f"Slow Morning & {sight_title}",
                "description": f"{sight_desc} Pick up artisan souvenirs and enjoy a relaxed final coffee.",
                "category": focus_interest,
            }
        else:
            day_title = f"{focus_interest}: {sight_title}"
            morning = {
                "time": "09:00 AM",
                "title": sight_title,
                "description": f"{sight_desc} Tailored around your interest in {focus_interest}.",
                "category": focus_interest,
            }

        afternoon = {
            "time": "01:15 PM",
            "title": f"{food_spot['name']} & {next_sight_title}",
            "description": f"Enjoy {food_pref} dining ({food_spot['specialty']}), then continue to {next_sight_title}: {next_sight_desc}",
            "category": "Food & Explore",
        }

        if idx == num_days - 1:
            evening = {
                "time": "05:30 PM",
                "title": f"Departure Transfer back to {source}",
                "description": f"Private/express transfer to departure terminal for your return journey to {source} with buffer time.",
                "category": "Transit",
            }
        else:
            evening = {
                "time": "07:00 PM",
                "title": f"Evening Promenade & {food_pref} Dinner",
                "description": f"Curated dinner suited for {travellers} traveller(s) matching '{food_pref}', followed by an atmospheric evening walk.",
                "category": "Dining & Evening",
            }

        day_plans.append(
            {
                "day": idx + 1,
                "date": cur_date,
                "title": day_title,
                "estimatedCost": per_day_est,
                "activities": [morning, afternoon, evening],
            }
        )

    trip_hash = hashlib.md5(f"{source}-{destination}-{start_dt.strftime('%Y-%m-%d')}".encode()).hexdigest()[:6].upper()
    note_line = f" Incorporating your note: \"{trip_details}\"." if trip_details else ""

    return {
        "tripId": f"ATP-{trip_hash}",
        "brand": "AI Travel Agent Planner",
        "summary": (
            f"A {num_days}-day {travel_time.lower()} journey from {source} to {destination} "
            f"designed for {travellers} traveller(s) within {sym}{int(budget):,} {currency}, "
            f"featuring {hotel_pref} stays and {food_pref} dining.{note_line}"
        ),
        "overview": {
            "source": source,
            "destination": destination,
            "startDate": start_dt.strftime("%Y-%m-%d"),
            "endDate": end_dt.strftime("%Y-%m-%d"),
            "durationDays": num_days,
            "travellers": travellers,
            "travelTime": travel_time,
            "budget": budget,
            "currency": currency,
            "currencySymbol": sym,
            "hotelPreference": hotel_pref,
            "foodPreference": food_pref,
            "interests": interest_cycle,
        },
        "transportPlan": {
            "recommendedMode": f"Direct Express / Flight ({source} ↔ {destination})",
            "scheduleNote": f"Timed around your '{travel_time}' preference with seamless hotel transfers.",
            "localTransitTip": f"Use rechargeable metro/regional passes in {destination} to save ~25% on daily rides.",
        },
        "budgetBreakdown": [
            {"category": "Accommodation", "amount": alloc_stay, "share": 36},
            {"category": "Transport & Transit", "amount": alloc_transport, "share": 26},
            {"category": "Food & Dining", "amount": alloc_food, "share": 18},
            {"category": "Activities & Entry", "amount": alloc_activities, "share": 12},
            {"category": "Smart Buffer", "amount": alloc_buffer, "share": 8},
        ],
        "hotelRecommendations": hotels,
        "foodRecommendations": foods,
        "days": day_plans,
        "packingAndTips": [
            f"Book your primary {hotel_pref} stay and intercity tickets early to lock in the {sym}{int(budget):,} target.",
            f"Save offline maps and key {food_pref} restaurant pins before departing {source}.",
            "Keep digital copies of travel insurance, IDs, and local transit QR passes.",
            f"Leave 2 hours of unscheduled buffer mid-trip for spontaneous {', '.join(interest_cycle[:2])} discoveries.",
        ],
    }
