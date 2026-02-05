import React, { useState, useEffect } from 'react'
import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
  ReferenceLine,
  Legend,
} from 'recharts'

const API_BASE = '/api'

export default function App() {
  const [prices, setPrices] = useState([])
  const [events, setEvents] = useState([])
  const [changePoint, setChangePoint] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)
  const [startDate, setStartDate] = useState('')
  const [endDate, setEndDate] = useState('')
  const [selectedEvent, setSelectedEvent] = useState(null)

  useEffect(() => {
    const fetchData = async () => {
      try {
        setLoading(true)
        const [pRes, eRes, cpRes] = await Promise.all([
          fetch(`${API_BASE}/prices`),
          fetch(`${API_BASE}/events`),
          fetch(`${API_BASE}/change-point`),
        ])
        const pData = await pRes.json()
        const eData = await eRes.json()
        setPrices(pData.prices || [])
        setEvents(eData.events || [])
        if (cpRes.ok) {
          const cpData = await cpRes.json()
          setChangePoint(cpData)
        }
      } catch (err) {
        setError(err.message)
      } finally {
        setLoading(false)
      }
    }
    fetchData()
  }, [])

  const filteredPrices = React.useMemo(() => {
    let data = [...prices]
    if (startDate) data = data.filter(d => d.Date >= startDate)
    if (endDate) data = data.filter(d => d.Date <= endDate)
    return data
  }, [prices, startDate, endDate])

  const formatTooltip = (value) => [`$${Number(value).toFixed(2)}/barrel`, 'Price']
  const formatXAxis = (d) => {
    if (!d) return ''
    const date = new Date(d)
    return date.getFullYear()
  }

  if (loading) return <div className="load">Loading dashboard...</div>
  if (error) return <div className="err">Error: {error}. Is the Flask API running on port 5000?</div>

  return (
    <div className="app">
      <header>
        <h1>Brent Oil Change Point Dashboard</h1>
        <p>Birhan Energies — Structural break analysis and event correlation</p>
      </header>

      <section className="filters">
        <label>Start date</label>
        <input type="date" value={startDate} onChange={e => setStartDate(e.target.value)} />
        <label>End date</label>
        <input type="date" value={endDate} onChange={e => setEndDate(e.target.value)} />
        <button onClick={() => { setStartDate(''); setEndDate(''); setSelectedEvent(null) }}>Reset</button>
      </section>

      {changePoint && (
        <section className="metrics">
          <div className="card">
            <span>Change Point</span>
            <strong>{changePoint.change_point_date}</strong>
          </div>
          <div className="card">
            <span>Before (avg)</span>
            <strong>${Number(changePoint.mu_before_usd).toFixed(2)}</strong>
          </div>
          <div className="card">
            <span>After (avg)</span>
            <strong>${Number(changePoint.mu_after_usd).toFixed(2)}</strong>
          </div>
          <div className="card highlight">
            <span>Estimated shift</span>
            <strong>{Number(changePoint.pct_change) >= 0 ? '+' : ''}{Number(changePoint.pct_change).toFixed(1)}%</strong>
          </div>
        </section>
      )}

      <section className="chart">
        <h2>Brent Oil Price (USD/barrel)</h2>
        <ResponsiveContainer width="100%" height={400}>
          <LineChart data={filteredPrices} margin={{ top: 20, right: 30, left: 20, bottom: 20 }}>
            <CartesianGrid strokeDasharray="3 3" stroke="#334155" />
            <XAxis dataKey="Date" tickFormatter={formatXAxis} stroke="#94a3b8" />
            <YAxis stroke="#94a3b8" tickFormatter={v => `$${v}`} />
            <Tooltip formatter={formatTooltip} contentStyle={{ background: '#1e293b', border: '1px solid #334155' }} />
            <Legend />
            <Line type="monotone" dataKey="Price" stroke="#3b82f6" strokeWidth={2} dot={false} name="Price" />
            {changePoint && (
              <ReferenceLine
                x={changePoint.change_point_date}
                stroke="#ef4444"
                strokeDasharray="5 5"
                label={{ value: 'Change point', fill: '#ef4444' }}
              />
            )}
            {selectedEvent && (
              <ReferenceLine
                x={selectedEvent.date}
                stroke="#22c55e"
                strokeDasharray="3 3"
                label={{ value: selectedEvent.event_name, fill: '#22c55e' }}
              />
            )}
          </LineChart>
        </ResponsiveContainer>
      </section>

      <section className="events">
        <h2>Event highlight</h2>
        <p>Select an event to show on the chart:</p>
        <div className="event-list">
          {events.map(ev => (
            <button
              key={ev.event_id}
              className={selectedEvent?.event_id === ev.event_id ? 'active' : ''}
              onClick={() => setSelectedEvent(selectedEvent?.event_id === ev.event_id ? null : ev)}
            >
              <span className="date">{ev.date}</span>
              <span className="name">{ev.event_name}</span>
              <span className="cat">{ev.category}</span>
            </button>
          ))}
        </div>
      </section>
    </div>
  )
}
