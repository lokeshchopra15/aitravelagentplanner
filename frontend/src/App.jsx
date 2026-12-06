import { useEffect, useState } from 'react';
import {
  Bot,
  Compass,
  DatabaseZap,
  Globe2,
  MapPin,
  Moon,
  ShieldCheck,
  Sparkles,
  Sun,
  Zap,
} from 'lucide-react';
import TripIntakeForm from './components/TripIntakeForm';
import ItineraryView from './components/ItineraryView';
import { LOCAL_DEMO_PRESETS } from './data/fallbackDemo';

const INITIAL_FORM = {
  source: LOCAL_DEMO_PRESETS[0].source,
  destination: LOCAL_DEMO_PRESETS[0].destination,
  startDate: LOCAL_DEMO_PRESETS[0].startDate,
  endDate: LOCAL_DEMO_PRESETS[0].endDate,
  travelTime: LOCAL_DEMO_PRESETS[0].travelTime,
  budget: LOCAL_DEMO_PRESETS[0].budget,
  currency: LOCAL_DEMO_PRESETS[0].currency,
  hotelPreference: LOCAL_DEMO_PRESETS[0].hotelPreference,
  foodPreference: LOCAL_DEMO_PRESETS[0].foodPreference,
  travellers: LOCAL_DEMO_PRESETS[0].travellers,
  interests: LOCAL_DEMO_PRESETS[0].interests,
  tripDetails: LOCAL_DEMO_PRESETS[0].tripDetails,
};

export default function App() {
  const [theme, setTheme] = useState('dark');
  const [form, setForm] = useState(INITIAL_FORM);
  const [presets, setPresets] = useState(LOCAL_DEMO_PRESETS);
  const [destinations, setDestinations] = useState([]);
  const [activePresetId, setActivePresetId] = useState(LOCAL_DEMO_PRESETS[0].id);

  const [itinerary, setItinerary] = useState(null);
  const [resultMeta, setResultMeta] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  useEffect(() => {
    document.documentElement.setAttribute('data-theme', theme);
  }, [theme]);

  useEffect(() => {
    let cancelled = false;

    async function bootstrap() {
      try {
        const res = await fetch('/api/demo-data');
        if (res.ok) {
          const json = await res.json();
          if (!cancelled) {
            if (json.presets?.length) setPresets(json.presets);
            if (json.destinations?.length) setDestinations(json.destinations);
          }
        }
      } catch {
        // Fallback local presets active
      }

      // Immediately load sample demo itinerary so the rich workspace is visible on load
      try {
        const demoRes = await fetch('/api/plan-trip', {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ ...INITIAL_FORM, useDemoOnly: true }),
        });
        if (demoRes.ok) {
          const demoJson = await demoRes.json();
          if (!cancelled && demoJson.itinerary) {
            setItinerary(demoJson.itinerary);
            setResultMeta({
              generationMode: demoJson.generationMode,
              modelUsed: demoJson.modelUsed,
              notice:
                'Showing live demo itinerary — customize any trip detail above and click "Generate AI Itinerary" for a personalized Gemini plan, or ask questions in the AI Concierge!',
            });
          }
        }
      } catch {
        // Ignore preview error if backend isn't running
      }
    }

    bootstrap();
    return () => {
      cancelled = true;
    };
  }, []);

  const handleFieldChange = (key, value) => {
    setForm((prev) => ({ ...prev, [key]: value }));
  };

  const handleToggleInterest = (interest) => {
    setForm((prev) => {
      const exists = prev.interests.includes(interest);
      return {
        ...prev,
        interests: exists
          ? prev.interests.filter((i) => i !== interest)
          : [...prev.interests, interest],
      };
    });
  };

  const applyPreset = async (preset) => {
    setActivePresetId(preset.id);
    const nextForm = {
      source: preset.source,
      destination: preset.destination,
      startDate: preset.startDate,
      endDate: preset.endDate,
      travelTime: preset.travelTime,
      budget: preset.budget,
      currency: preset.currency || 'USD',
      hotelPreference: preset.hotelPreference,
      foodPreference: preset.foodPreference,
      travellers: preset.travellers,
      interests: preset.interests || [],
      tripDetails: preset.tripDetails || '',
    };
    setForm(nextForm);
    setError('');
    await generateTrip(true, nextForm);
  };

  const generateTrip = async (useDemoOnly = false, overrideForm = null) => {
    const payload = overrideForm || form;
    if (!payload.source?.trim() || !payload.destination?.trim()) {
      setError('Please enter both your starting source and your destination.');
      return;
    }

    setError('');
    setLoading(true);

    try {
      const res = await fetch('/api/plan-trip', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ ...payload, useDemoOnly }),
      });
      const json = await res.json();
      if (!res.ok) {
        throw new Error(json.error || 'Could not generate itinerary.');
      }

      setItinerary(json.itinerary);
      setResultMeta({
        generationMode: json.generationMode,
        modelUsed: json.modelUsed,
        notice: json.notice,
      });

      setTimeout(() => {
        document.getElementById('itinerary-results')?.scrollIntoView({ behavior: 'smooth' });
      }, 100);
    } catch (err) {
      setError(
        err.message ||
          'Unable to reach Flask backend. Ensure the Python Flask server is running on port 5000.'
      );
    } finally {
      setLoading(false);
    }
  };

  const pickShowcaseDestination = (destName) => {
    setForm((prev) => ({ ...prev, destination: destName }));
    document.getElementById('planner-form')?.scrollIntoView({ behavior: 'smooth' });
  };

  return (
    <div className="app-shell">
      {/* Top Navigation */}
      <header className="topbar">
        <div className="container topbar-inner">
          <div className="brand">
            <div className="brand-mark">
              <Compass size={22} />
            </div>
            <div>
              <p className="brand-title">AI Travel Agent Planner</p>
              <p className="brand-sub">Smart Itinerary &amp; Concierge Studio</p>
            </div>
          </div>

          <div className="topbar-actions">
            <span className="pill pill-teal">
              <ShieldCheck size={14} /> No Login Required
            </span>
            <span className="pill">
              <DatabaseZap size={14} /> Zero Database
            </span>
            <button
              type="button"
              className="theme-toggle"
              aria-label="Toggle color theme"
              onClick={() => setTheme((t) => (t === 'dark' ? 'light' : 'dark'))}
            >
              {theme === 'dark' ? <Sun size={15} /> : <Moon size={15} />}
              {theme === 'dark' ? 'Light Mode' : 'Dark Mode'}
            </button>
          </div>
        </div>
      </header>

      {/* Full-Cover Cinematic Northeast Hill Station Hero */}
      <section className="hero-cover">
        <img
          src="/hero-northeast-hills.jpg"
          alt="Northeast India Himalayan hill station town at twilight"
          className="hero-bg-img"
        />
        <div className="hero-overlay" />
        <div className="hero-glow-orb" />

        <div className="container hero-inner">
          <div className="hero-grid">
            <div>
              <div className="hero-badge">
                <Sparkles size={14} /> AI Travel Agent Planner
              </div>
              <h1>Every trip detail, crafted into one intelligent plan.</h1>
              <p>
                From misty Northeast hill stations to global cities — enter your source,
                destination, dates, travel pace, budget, hotel style, food preference, and
                interests to craft your itinerary and ask follow-up questions live.
              </p>
              <div className="hero-cta-row">
                <a href="#planner-form" className="btn btn-primary" style={{ textDecoration: 'none' }}>
                  <Sparkles size={16} /> Start Planning Trip
                </a>
                <a
                  href="#itinerary-results"
                  className="btn hero-btn-glass"
                  style={{ textDecoration: 'none' }}
                >
                  <Bot size={16} /> View Sample Plan &amp; AI Chat
                </a>
              </div>
              <div className="hero-location-tag">
                <MapPin size={13} color="#fb923c" /> Featured Backdrop: Northeast Himalayan Hill Town • Twilight Overlook
              </div>
            </div>

            <div className="hero-stats-grid">
              <div className="hero-stat-card">
                <div className="hero-stat-icon">
                  <Sparkles size={17} />
                </div>
                <strong>Gemini AI Engine</strong>
                <span>Live personalized itineraries &amp; smart transit plans</span>
              </div>
              <div className="hero-stat-card">
                <div
                  className="hero-stat-icon"
                  style={{ background: 'rgba(45, 212, 191, 0.2)', color: '#5eead4' }}
                >
                  <Bot size={17} />
                </div>
                <strong>Ask AI Concierge</strong>
                <span>Ask follow-up questions after your plan is ready</span>
              </div>
              <div className="hero-stat-card">
                <div className="hero-stat-icon">
                  <Zap size={17} />
                </div>
                <strong>Rich Demo Presets</strong>
                <span>4 curated sample trips + destination explorer</span>
              </div>
              <div className="hero-stat-card">
                <div
                  className="hero-stat-icon"
                  style={{ background: 'rgba(45, 212, 191, 0.2)', color: '#5eead4' }}
                >
                  <ShieldCheck size={17} />
                </div>
                <strong>100% Stateless</strong>
                <span>No database, no sign-up, instant privacy</span>
              </div>
            </div>
          </div>
        </div>
      </section>

      <main className="container">

        {/* Quick-Fill Demo Trips */}
        <section className="presets-section anim-enter">
          <div className="section-head">
            <div>
              <h2>Quick-Fill Demo Trips</h2>
              <p>Click any curated trip to auto-fill all details and preview its full plan.</p>
            </div>
          </div>

          <div className="presets-grid">
            {presets.map((preset) => (
              <button
                key={preset.id}
                type="button"
                className={`preset-card ${activePresetId === preset.id ? 'active' : ''}`}
                onClick={() => applyPreset(preset)}
              >
                <div className="preset-img-wrap">
                  <img className="preset-img" src={preset.image} alt={preset.title} />
                </div>
                <div className="preset-body">
                  <span className="preset-tag">{preset.tag}</span>
                  <p className="preset-title">{preset.title}</p>
                  <p className="preset-meta">
                    {preset.source} → {preset.destination}
                  </p>
                  <p className="preset-meta" style={{ marginTop: 4, fontWeight: 700, color: 'var(--teal)' }}>
                    ${Number(preset.budget).toLocaleString()} • {preset.travellers} travellers
                  </p>
                </div>
              </button>
            ))}
          </div>
        </section>

        {error && (
          <div className="banner banner-error">
            <span>{error}</span>
          </div>
        )}

        {/* Complete Spacious Form */}
        <TripIntakeForm
          form={form}
          onChange={handleFieldChange}
          onToggleInterest={handleToggleInterest}
          onSubmit={(demoFlag) => generateTrip(demoFlag)}
          onDemoPreview={() => generateTrip(true)}
          loading={loading}
        />

        {/* Full Itinerary + Persistent Ask AI Travel Agent */}
        <ItineraryView key={itinerary?.tripId || 'empty'} data={itinerary} meta={resultMeta} />

        {/* Explore Demo Destinations */}
        {destinations.length > 0 && (
          <section className="dest-section anim-enter">
            <div className="section-head">
              <div>
                <h2>Explore Demo Destinations</h2>
                <p>Click any destination card to load it directly into your trip planner.</p>
              </div>
            </div>

            <div className="dest-grid">
              {destinations.map((d) => (
                <div key={d.destination} className="card dest-card">
                  <img src={d.image} alt={d.destination} />
                  <div className="dest-card-body">
                    <div>
                      <div
                        style={{
                          display: 'flex',
                          justifyContent: 'space-between',
                          fontSize: '0.78rem',
                          color: 'var(--teal)',
                          fontWeight: 700,
                        }}
                      >
                        <span>
                          <Globe2 size={12} style={{ verticalAlign: 'middle' }} /> {d.country}
                        </span>
                        <span>{d.bestTime}</span>
                      </div>
                      <h3 style={{ margin: '6px 0', fontSize: '1.1rem' }}>{d.destination}</h3>
                      <p style={{ fontSize: '0.86rem', color: 'var(--ink-soft)', margin: 0 }}>
                        {d.highlight}
                      </p>
                    </div>
                    <div>
                      <div
                        style={{
                          fontSize: '0.8rem',
                          fontWeight: 700,
                          color: 'var(--ink-muted)',
                          marginBottom: 10,
                        }}
                      >
                        Avg Budget: {d.avgDailyBudget}
                      </div>
                      <button
                        type="button"
                        className="btn btn-secondary"
                        style={{ width: '100%', padding: '10px 12px' }}
                        onClick={() => pickShowcaseDestination(d.destination)}
                      >
                        Plan {d.destination.split(',')[0]}
                      </button>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </section>
        )}
      </main>

      <footer className="footer">
        <div
          className="container"
          style={{ display: 'flex', justifyContent: 'space-between', flexWrap: 'wrap', gap: 10 }}
        >
          <span>
            <strong>AI Travel Agent Planner</strong> — React + Python Flask + Gemini API
          </span>
          <span>Stateless Demo Edition • No Database • No Login Required</span>
        </div>
      </footer>
    </div>
  );
}
