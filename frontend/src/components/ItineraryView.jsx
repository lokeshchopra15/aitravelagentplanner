import { useEffect, useRef, useState } from 'react';
import {
  Bot,
  Calendar,
  CheckCircle2,
  Compass,
  Copy,
  Hotel,
  MapPin,
  Printer,
  Send,
  Sparkles,
  Train,
  Users,
  Utensils,
  Wallet,
} from 'lucide-react';

const QUICK_PROMPTS = [
  'Suggest 2 hidden gems',
  'How to save 15%?',
  'Best local breakfast?',
  'Packing checklist',
];

export default function ItineraryView({ data, meta }) {
  const [activeTab, setActiveTab] = useState('itinerary');
  const [copied, setCopied] = useState(false);
  const [chatInput, setChatInput] = useState('');
  const [chatLoading, setChatLoading] = useState(false);
  const [messages, setMessages] = useState([
    {
      role: 'assistant',
      text: `Your ${data?.overview?.destination || 'trip'} plan is ready! Ask me anything — swap activities, adjust hotels or dining, trim costs, or get local transit & packing tips.`,
    },
  ]);

  const messagesEndRef = useRef(null);

  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages, chatLoading]);

  if (!data) return null;

  const {
    overview,
    summary,
    transportPlan,
    budgetBreakdown,
    hotelRecommendations,
    foodRecommendations,
    days,
    packingAndTips,
  } = data;
  const sym = overview?.currencySymbol || '$';

  const handleCopySummary = async () => {
    const lines = [
      `AI Travel Agent Planner — ${overview.source} → ${overview.destination}`,
      `Dates: ${overview.startDate} to ${overview.endDate} (${overview.durationDays} days)`,
      `Travellers: ${overview.travellers} | Budget: ${sym}${Number(overview.budget).toLocaleString()} ${overview.currency}`,
      `Hotel: ${overview.hotelPreference} | Food: ${overview.foodPreference}`,
      '',
      summary,
      '',
      ...(days || []).map(
        (d) =>
          `Day ${d.day} (${d.date}): ${d.title}\n` +
          (d.activities || []).map((a) => `  - ${a.time}: ${a.title} — ${a.description}`).join('\n')
      ),
    ];
    try {
      await navigator.clipboard.writeText(lines.join('\n'));
      setCopied(true);
      setTimeout(() => setCopied(false), 2000);
    } catch {
      // Ignore clipboard failure
    }
  };

  const sendChat = async (textToSend) => {
    const trimmed = (textToSend ?? chatInput).trim();
    if (!trimmed || chatLoading) return;

    const nextHistory = [...messages, { role: 'user', text: trimmed }];
    setMessages(nextHistory);
    setChatInput('');
    setChatLoading(true);

    try {
      const res = await fetch('/api/agent-chat', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          itinerary: data,
          message: trimmed,
          history: nextHistory,
        }),
      });
      const json = await res.json();
      setMessages((prev) => [
        ...prev,
        {
          role: 'assistant',
          text: json.reply || 'Here is a custom tip for your trip!',
        },
      ]);
    } catch {
      setMessages((prev) => [
        ...prev,
        {
          role: 'assistant',
          text: `For ${overview.destination} (${overview.foodPreference}, ${overview.hotelPreference}), try reserving flagship sights early in the day and keeping evenings open for local dining.`,
        },
      ]);
    } finally {
      setChatLoading(false);
    }
  };

  return (
    <section id="itinerary-results" className="results-shell anim-enter">
      {/* Hero Summary Card */}
      <div className="itinerary-hero">
        <div className="itinerary-hero-top">
          <div>
            <div style={{ display: 'flex', gap: 8, flexWrap: 'wrap', alignItems: 'center' }}>
              <span
                className="pill"
                style={{
                  background: meta?.generationMode === 'gemini' ? 'var(--teal)' : 'var(--accent)',
                  color: meta?.generationMode === 'gemini' ? '#042f2e' : '#fff',
                  borderColor: 'transparent',
                }}
              >
                <Sparkles size={13} />
                {meta?.generationMode === 'gemini'
                  ? `Gemini AI (${meta.modelUsed})`
                  : 'Demo Preview Plan'}
              </span>
              <span className="meta-chip" style={{ margin: 0 }}>
                Trip ID: {data.tripId}
              </span>
            </div>

            <h2>
              {overview.source} → {overview.destination}
            </h2>
            <p>{summary}</p>
          </div>

          <div className="no-print" style={{ display: 'flex', gap: 10 }}>
            <button type="button" className="btn btn-secondary" onClick={handleCopySummary}>
              <Copy size={15} /> {copied ? 'Copied!' : 'Copy Plan'}
            </button>
            <button type="button" className="btn btn-secondary" onClick={() => window.print()}>
              <Printer size={15} /> Print / PDF
            </button>
          </div>
        </div>

        <div className="meta-strip">
          <span className="meta-chip">
            <Calendar size={14} /> {overview.startDate} → {overview.endDate} ({overview.durationDays}d)
          </span>
          <span className="meta-chip">
            <Users size={14} /> {overview.travellers} Traveller(s)
          </span>
          <span className="meta-chip">
            <Wallet size={14} /> {sym}
            {Number(overview.budget).toLocaleString()} {overview.currency}
          </span>
          <span className="meta-chip">
            <Hotel size={14} /> {overview.hotelPreference}
          </span>
          <span className="meta-chip">
            <Utensils size={14} /> {overview.foodPreference}
          </span>
        </div>
      </div>

      {meta?.notice && (
        <div className={`banner ${meta.generationMode === 'gemini' ? 'banner-info' : 'banner-warn'}`}>
          <Bot size={17} />
          <span>{meta.notice}</span>
        </div>
      )}

      {/* 2-Column Workspace: Itinerary + Sticky Ask AI Concierge */}
      <div className="workspace-grid">
        <div>
          <div className="tabs-bar no-print">
            <button
              type="button"
              className={`tab-btn ${activeTab === 'itinerary' ? 'active' : ''}`}
              onClick={() => setActiveTab('itinerary')}
            >
              <Compass size={15} /> Day-by-Day ({days?.length || 0})
            </button>
            <button
              type="button"
              className={`tab-btn ${activeTab === 'budget' ? 'active' : ''}`}
              onClick={() => setActiveTab('budget')}
            >
              <Wallet size={15} /> Budget &amp; Transit
            </button>
            <button
              type="button"
              className={`tab-btn ${activeTab === 'stays' ? 'active' : ''}`}
              onClick={() => setActiveTab('stays')}
            >
              <Hotel size={15} /> Hotels &amp; Food
            </button>
          </div>

          {activeTab === 'itinerary' && (
            <div className="day-stack">
              {(days || []).map((day, dIdx) => (
                <div
                  key={day.day}
                  className="card day-card"
                  style={{ animationDelay: `${Math.min(dIdx * 65, 350)}ms` }}
                >
                  <div className="day-header">
                    <div style={{ display: 'flex', alignItems: 'center', gap: 12, flexWrap: 'wrap' }}>
                      <span className="day-badge">
                        Day {day.day} • {day.date}
                      </span>
                      <h3 style={{ margin: 0, fontSize: '1.15rem' }}>{day.title}</h3>
                    </div>
                    <span className="pill">
                      Est. {sym}
                      {Number(day.estimatedCost || 0).toLocaleString()}
                    </span>
                  </div>

                  <div className="activity-list">
                    {(day.activities || []).map((act, idx) => (
                      <div key={idx} className="activity-item">
                        <div className="activity-time">{act.time}</div>
                        <div>
                          <div style={{ fontWeight: 700, marginBottom: 4 }}>
                            {act.title}
                            {act.category && <span className="activity-cat">{act.category}</span>}
                          </div>
                          <div style={{ fontSize: '0.89rem', color: 'var(--ink-soft)' }}>
                            {act.description}
                          </div>
                        </div>
                      </div>
                    ))}
                  </div>
                </div>
              ))}

              {packingAndTips?.length > 0 && (
                <div className="card panel anim-enter">
                  <h3 style={{ marginTop: 0, marginBottom: 14 }}>Smart Agent Checklist</h3>
                  <div className="two-col" style={{ gap: 12 }}>
                    {packingAndTips.map((tip, i) => (
                      <div
                        key={i}
                        style={{
                          display: 'flex',
                          gap: 10,
                          alignItems: 'flex-start',
                          padding: 13,
                          borderRadius: 12,
                          background: 'var(--input-bg)',
                          border: '1px solid var(--border)',
                        }}
                      >
                        <CheckCircle2
                          size={17}
                          color="var(--teal)"
                          style={{ flexShrink: 0, marginTop: 2 }}
                        />
                        <span style={{ fontSize: '0.88rem', color: 'var(--ink-soft)' }}>{tip}</span>
                      </div>
                    ))}
                  </div>
                </div>
              )}
            </div>
          )}

          {activeTab === 'budget' && (
            <div className="two-col anim-enter">
              <div className="card panel">
                <h3 style={{ marginTop: 0 }}>
                  Budget Split ({sym}
                  {Number(overview.budget).toLocaleString()} {overview.currency})
                </h3>
                <p style={{ color: 'var(--ink-muted)', fontSize: '0.86rem', marginTop: -4 }}>
                  Allocated for {overview.travellers} traveller(s) • {overview.durationDays} day(s)
                </p>
                {(budgetBreakdown || []).map((item) => (
                  <div key={item.category} className="budget-row">
                    <div className="budget-row-top">
                      <span>{item.category}</span>
                      <span>
                        {sym}
                        {Number(item.amount).toLocaleString()} ({item.share}%)
                      </span>
                    </div>
                    <div className="progress-track">
                      <div
                        className="progress-fill"
                        style={{ width: `${Math.min(100, item.share)}%` }}
                      />
                    </div>
                  </div>
                ))}
              </div>

              <div className="card panel">
                <h3 style={{ marginTop: 0 }}>
                  <Train size={18} style={{ verticalAlign: 'middle', marginRight: 6 }} />
                  Transit Strategy
                </h3>
                <div style={{ display: 'flex', flexDirection: 'column', gap: 12 }}>
                  <div style={{ padding: 14, borderRadius: 12, background: 'var(--input-bg)', border: '1px solid var(--border)' }}>
                    <div style={{ fontSize: '0.74rem', fontWeight: 700, color: 'var(--teal)', textTransform: 'uppercase' }}>
                      Recommended Mode
                    </div>
                    <div style={{ fontWeight: 700, marginTop: 4 }}>{transportPlan?.recommendedMode}</div>
                  </div>
                  <div style={{ padding: 14, borderRadius: 12, background: 'var(--input-bg)', border: '1px solid var(--border)' }}>
                    <div style={{ fontSize: '0.74rem', fontWeight: 700, color: 'var(--teal)', textTransform: 'uppercase' }}>
                      Schedule Alignment
                    </div>
                    <div style={{ fontSize: '0.89rem', color: 'var(--ink-soft)', marginTop: 4 }}>
                      {transportPlan?.scheduleNote}
                    </div>
                  </div>
                  <div style={{ padding: 14, borderRadius: 12, background: 'var(--teal-soft)', border: '1px solid rgba(45, 212, 191, 0.25)' }}>
                    <div style={{ fontSize: '0.74rem', fontWeight: 700, color: 'var(--teal)', textTransform: 'uppercase' }}>
                      Local Transit Tip
                    </div>
                    <div style={{ fontSize: '0.89rem', color: 'var(--ink)', marginTop: 4 }}>
                      {transportPlan?.localTransitTip}
                    </div>
                  </div>
                </div>
              </div>
            </div>
          )}

          {activeTab === 'stays' && (
            <div className="anim-enter" style={{ display: 'flex', flexDirection: 'column', gap: 22 }}>
              <div>
                <h3 style={{ margin: '0 0 12px' }}>Stays ({overview.hotelPreference})</h3>
                <div className="two-col">
                  {(hotelRecommendations || []).map((h, i) => (
                    <div key={i} className="card panel">
                      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 8 }}>
                        <span className="pill" style={{ background: 'var(--accent-soft)', color: 'var(--accent)', borderColor: 'transparent' }}>
                          {h.tier}
                        </span>
                        <span style={{ fontWeight: 700, fontSize: '0.85rem' }}>★ {h.rating}</span>
                      </div>
                      <h4 style={{ margin: '4px 0', fontSize: '1.05rem' }}>{h.name}</h4>
                      <div style={{ fontSize: '0.81rem', color: 'var(--ink-muted)', display: 'flex', alignItems: 'center', gap: 4, marginBottom: 10 }}>
                        <MapPin size={13} /> {h.area}
                      </div>
                      <p style={{ fontSize: '0.87rem', color: 'var(--ink-soft)', margin: '0 0 12px' }}>{h.why}</p>
                      <div style={{ fontWeight: 700, color: 'var(--teal)' }}>
                        ~{sym}{h.pricePerNight} / night
                      </div>
                    </div>
                  ))}
                </div>
              </div>

              <div>
                <h3 style={{ margin: '0 0 12px' }}>Dining ({overview.foodPreference})</h3>
                <div className="two-col">
                  {(foodRecommendations || []).map((f, i) => (
                    <div key={i} className="card panel">
                      <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 8 }}>
                        <span className="pill pill-teal">{f.cuisine}</span>
                        <span style={{ fontWeight: 700, color: 'var(--accent)' }}>{f.priceRange}</span>
                      </div>
                      <h4 style={{ margin: '4px 0 6px', fontSize: '1.05rem' }}>{f.name}</h4>
                      <p style={{ fontSize: '0.87rem', color: 'var(--ink-soft)', margin: 0 }}>{f.specialty}</p>
                    </div>
                  ))}
                </div>
              </div>
            </div>
          )}
        </div>

        {/* Sticky Ask AI Travel Agent Panel */}
        <aside className="card concierge-card no-print">
          <div className="concierge-header">
            <div className="concierge-avatar">
              <Bot size={20} />
            </div>
            <div>
              <div style={{ fontWeight: 700, fontSize: '0.95rem' }}>Ask AI Travel Agent</div>
              <div style={{ fontSize: '0.75rem', color: 'var(--ink-muted)' }}>
                Ask anything about your trip plan
              </div>
            </div>
          </div>

          <div className="concierge-prompts">
            {QUICK_PROMPTS.map((q) => (
              <button key={q} type="button" className="chip" onClick={() => sendChat(q)}>
                {q}
              </button>
            ))}
          </div>

          <div className="chat-messages">
            {messages.map((m, idx) => (
              <div key={idx} className={`msg ${m.role === 'user' ? 'msg-user' : 'msg-bot'}`}>
                {m.text}
              </div>
            ))}
            {chatLoading && <div className="msg msg-bot">Thinking through your trip...</div>}
            <div ref={messagesEndRef} />
          </div>

          <form
            className="chat-input-bar"
            onSubmit={(e) => {
              e.preventDefault();
              sendChat();
            }}
          >
            <input
              type="text"
              placeholder="Ask a follow-up question..."
              value={chatInput}
              onChange={(e) => setChatInput(e.target.value)}
            />
            <button
              type="submit"
              className="btn btn-primary"
              style={{ padding: '10px 14px' }}
              disabled={chatLoading || !chatInput.trim()}
            >
              <Send size={15} />
            </button>
          </form>
        </aside>
      </div>
    </section>
  );
}
