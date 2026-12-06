import {
  Calendar,
  Clock,
  Compass,
  DollarSign,
  FileText,
  Hotel,
  MapPin,
  Navigation,
  Sparkles,
  Users,
  Utensils,
  Zap,
} from 'lucide-react';
import {
  CURRENCY_OPTIONS,
  FOOD_OPTIONS,
  HOTEL_OPTIONS,
  INTEREST_OPTIONS,
  TRAVEL_TIME_OPTIONS,
} from '../data/fallbackDemo';

function calcDays(startDate, endDate) {
  if (!startDate || !endDate) return null;
  const s = new Date(startDate);
  const e = new Date(endDate);
  if (Number.isNaN(s.getTime()) || Number.isNaN(e.getTime()) || e < s) return null;
  return Math.round((e - s) / (1000 * 60 * 60 * 24)) + 1;
}

export default function TripIntakeForm({
  form,
  onChange,
  onToggleInterest,
  onSubmit,
  onDemoPreview,
  loading,
}) {
  const days = calcDays(form.startDate, form.endDate);

  return (
    <form
      id="planner-form"
      className="card planner-card anim-enter"
      onSubmit={(e) => {
        e.preventDefault();
        onSubmit(false);
      }}
    >
      <div className="section-head" style={{ marginBottom: 6 }}>
        <div>
          <h2>Customize Your Trip Details</h2>
          <p>
            Enter your source, destination, dates, budget, stays, food preference, and interests —
            then build your plan or ask the AI Travel Agent below.
          </p>
        </div>
        {days && (
          <span className="pill pill-teal">
            <Calendar size={14} /> {days} {days === 1 ? 'Day' : 'Days'} Trip
          </span>
        )}
      </div>

      <div className="form-blocks">
        {/* Block 1: Route & Timing */}
        <div className="form-block">
          <h3 className="form-block-title">
            <Navigation size={15} /> 1. Route, Dates &amp; Travel Time
          </h3>
          <div className="form-grid-3">
            <div className="field">
              <label htmlFor="source">
                <MapPin size={14} /> Source (Starting From) *
              </label>
              <input
                id="source"
                type="text"
                required
                placeholder="e.g., Mumbai, India"
                value={form.source}
                onChange={(e) => onChange('source', e.target.value)}
              />
            </div>

            <div className="field">
              <label htmlFor="destination">
                <Compass size={14} /> Destination *
              </label>
              <input
                id="destination"
                type="text"
                required
                placeholder="e.g., Kyoto & Tokyo, Japan"
                value={form.destination}
                onChange={(e) => onChange('destination', e.target.value)}
              />
            </div>

            <div className="field">
              <label htmlFor="travelTime">
                <Clock size={14} /> Travel Time &amp; Pace
              </label>
              <select
                id="travelTime"
                value={
                  TRAVEL_TIME_OPTIONS.includes(form.travelTime) ? form.travelTime : '__custom__'
                }
                onChange={(e) => {
                  if (e.target.value !== '__custom__') onChange('travelTime', e.target.value);
                }}
              >
                {TRAVEL_TIME_OPTIONS.map((opt) => (
                  <option key={opt} value={opt}>
                    {opt}
                  </option>
                ))}
                {!TRAVEL_TIME_OPTIONS.includes(form.travelTime) && (
                  <option value="__custom__">{form.travelTime}</option>
                )}
              </select>
            </div>

            <div className="field">
              <label htmlFor="startDate">
                <Calendar size={14} /> Start Date *
              </label>
              <input
                id="startDate"
                type="date"
                required
                value={form.startDate}
                onChange={(e) => onChange('startDate', e.target.value)}
              />
            </div>

            <div className="field">
              <label htmlFor="endDate">
                <Calendar size={14} /> End Date *
              </label>
              <input
                id="endDate"
                type="date"
                required
                min={form.startDate || undefined}
                value={form.endDate}
                onChange={(e) => onChange('endDate', e.target.value)}
              />
            </div>

            <div className="field">
              <label htmlFor="travellers">
                <Users size={14} /> No. of Travellers
              </label>
              <div className="stepper">
                <button
                  type="button"
                  aria-label="Decrease travellers"
                  onClick={() =>
                    onChange('travellers', Math.max(1, Number(form.travellers || 1) - 1))
                  }
                >
                  −
                </button>
                <input
                  id="travellers"
                  type="number"
                  min={1}
                  max={20}
                  value={form.travellers}
                  onChange={(e) =>
                    onChange('travellers', Math.max(1, Math.min(20, Number(e.target.value) || 1)))
                  }
                />
                <button
                  type="button"
                  aria-label="Increase travellers"
                  onClick={() =>
                    onChange('travellers', Math.min(20, Number(form.travellers || 1) + 1))
                  }
                >
                  +
                </button>
              </div>
            </div>
          </div>
        </div>

        {/* Block 2: Budget & Hotel Preference */}
        <div className="form-block">
          <h3 className="form-block-title">
            <Hotel size={15} /> 2. Budget &amp; Hotel Preference
          </h3>
          <div className="form-grid-2">
            <div className="field">
              <label htmlFor="budget">
                <DollarSign size={14} /> Total Trip Budget *
              </label>
              <div className="budget-group">
                <select
                  aria-label="Currency"
                  value={form.currency}
                  onChange={(e) => onChange('currency', e.target.value)}
                >
                  {CURRENCY_OPTIONS.map((c) => (
                    <option key={c} value={c}>
                      {c}
                    </option>
                  ))}
                </select>
                <input
                  id="budget"
                  type="number"
                  min={100}
                  step={50}
                  required
                  placeholder="e.g., 2500"
                  value={form.budget}
                  onChange={(e) => onChange('budget', e.target.value)}
                />
              </div>
            </div>

            <div className="field">
              <label htmlFor="hotelPreference">
                <Hotel size={14} /> Hotel Preference
              </label>
              <input
                id="hotelPreference"
                type="text"
                placeholder="Choose a style below or type custom..."
                value={form.hotelPreference}
                onChange={(e) => onChange('hotelPreference', e.target.value)}
              />
              <div className="chips-wrap" style={{ marginTop: 4 }}>
                {HOTEL_OPTIONS.map((opt) => (
                  <button
                    key={opt}
                    type="button"
                    className={`chip ${form.hotelPreference === opt ? 'selected' : ''}`}
                    onClick={() => onChange('hotelPreference', opt)}
                  >
                    {opt}
                  </button>
                ))}
              </div>
            </div>
          </div>
        </div>

        {/* Block 3: Food, Interests & Trip Details */}
        <div className="form-block">
          <h3 className="form-block-title">
            <Utensils size={15} /> 3. Food Preference, Interests &amp; Trip Details
          </h3>
          <div className="form-grid-2">
            <div className="field">
              <label htmlFor="foodPreference">
                <Utensils size={14} /> Food Preference
              </label>
              <input
                id="foodPreference"
                type="text"
                placeholder="Choose below or type custom (e.g., Jain / Vegan)"
                value={form.foodPreference}
                onChange={(e) => onChange('foodPreference', e.target.value)}
              />
              <div className="chips-wrap" style={{ marginTop: 4 }}>
                {FOOD_OPTIONS.map((opt) => (
                  <button
                    key={opt}
                    type="button"
                    className={`chip ${form.foodPreference === opt ? 'selected' : ''}`}
                    onClick={() => onChange('foodPreference', opt)}
                  >
                    {opt}
                  </button>
                ))}
              </div>
            </div>

            <div className="field">
              <label>
                <Sparkles size={14} /> Interests
              </label>
              <div className="chips-wrap">
                {INTEREST_OPTIONS.map((interest) => {
                  const active = form.interests.includes(interest);
                  return (
                    <button
                      key={interest}
                      type="button"
                      className={`chip ${active ? 'selected-accent' : ''}`}
                      onClick={() => onToggleInterest(interest)}
                    >
                      {interest}
                    </button>
                  );
                })}
              </div>
            </div>

            <div className="field span-2">
              <label htmlFor="tripDetails">
                <FileText size={14} /> Extra Trip Details &amp; Special Requests
              </label>
              <textarea
                id="tripDetails"
                rows={2}
                placeholder="Any specific landmarks, flight/rail needs, celebration notes, or pace requests..."
                value={form.tripDetails}
                onChange={(e) => onChange('tripDetails', e.target.value)}
              />
            </div>
          </div>
        </div>
      </div>

      <div className="form-actions">
        <span style={{ fontSize: '0.84rem', color: 'var(--ink-muted)' }}>
          Powered by Gemini AI on Python Flask • No database, no login required.
        </span>

        <div style={{ display: 'flex', gap: 10, flexWrap: 'wrap' }}>
          <button
            type="button"
            className="btn btn-secondary"
            disabled={loading}
            onClick={onDemoPreview}
          >
            <Zap size={16} /> Preview Demo Plan
          </button>
          <button type="submit" className="btn btn-primary" disabled={loading}>
            <Sparkles size={16} />
            {loading ? 'Crafting AI Plan...' : 'Generate AI Itinerary'}
          </button>
        </div>
      </div>

      {loading && <div className="generating-strip" />}
    </form>
  );
}
