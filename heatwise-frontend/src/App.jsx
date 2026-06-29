import React, { useState } from 'react';
import './App.css';

function App() {
  const [formData, setFormData] = useState({
    ndvi: 0.15,
    building_density: 0.80,
    road_density: 0.70,
    water_distance: 4,
    budget: 50000000,
    current_temp: 44,
  });

  const [loading, setLoading] = useState(false);
  const [results, setResults] = useState(null);
  const [error, setError] = useState(null);

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData(prev => ({ ...prev, [name]: parseFloat(value) }));
  };

  const analyze = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError(null);
    try {
      const params = new URLSearchParams(formData);
      const res = await fetch(`http://localhost:8000/full-analysis?${params.toString()}`);
      if (!res.ok) throw new Error('Failed to fetch analysis');
      const data = await res.json();
      setResults(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="dashboard-container">
       <header className="header">
          <h1>HeatWise AI</h1>
          <p>Urban Heat Island Mitigation & Analysis Dashboard</p>
       </header>

       <main className="main-content">
          <section className="input-panel panel">
             <h2>Simulation Parameters</h2>
             <form onSubmit={analyze} className="form-grid">
                <div className="input-group">
                   <label>NDVI (Vegetation Index 0-1)</label>
                   <input type="number" step="0.01" name="ndvi" value={formData.ndvi} onChange={handleChange} required />
                </div>
                <div className="input-group">
                   <label>Building Density (0-1)</label>
                   <input type="number" step="0.01" name="building_density" value={formData.building_density} onChange={handleChange} required />
                </div>
                <div className="input-group">
                   <label>Road Density (0-1)</label>
                   <input type="number" step="0.01" name="road_density" value={formData.road_density} onChange={handleChange} required />
                </div>
                <div className="input-group">
                   <label>Water Distance (km)</label>
                   <input type="number" step="0.1" name="water_distance" value={formData.water_distance} onChange={handleChange} required />
                </div>
                <div className="input-group">
                   <label>Budget (₹)</label>
                   <input type="number" name="budget" value={formData.budget} onChange={handleChange} required />
                </div>
                <div className="input-group">
                   <label>Current Temp (°C)</label>
                   <input type="number" step="0.1" name="current_temp" value={formData.current_temp} onChange={handleChange} required />
                </div>
                <button type="submit" className="primary-btn" disabled={loading}>
                   {loading ? 'Analyzing...' : 'Run Analysis'}
                </button>
             </form>
          </section>

          <section className="results-panel">
            {error && <div className="error-alert">{error}</div>}
            {!results && !error && !loading && (
              <div className="empty-state">
                <div className="pulse-circle"></div>
                <p>Enter parameters and run analysis to see mitigation strategies.</p>
              </div>
            )}
            {loading && (
              <div className="loading-state">
                <div className="spinner"></div>
                <p>Computing optimal heat mitigation strategies...</p>
              </div>
            )}
            {results && !loading && (
              <div className="results-grid">
                 <div className="card overview-card">
                   <h3>Heat Risk Overview</h3>
                   <div className="metric">
                     <span className="label">Heat Score</span>
                     <span className="value">{results.heat_score.toFixed(2)}</span>
                   </div>
                   <div className="metric">
                     <span className="label">Risk Level</span>
                     <span className={`badge risk-${results.risk_level.toLowerCase()}`}>{results.risk_level}</span>
                   </div>
                   <div className="metric">
                     <span className="label">Priority Score</span>
                     <span className="value">{results.priority_score}</span>
                   </div>
                 </div>

                 <div className="card temp-card">
                   <h3>Temperature Impact</h3>
                   <div className="temp-display">
                     <div className="temp before">
                        <span>{results.simulation.before_temperature}°C</span>
                        <label>Before</label>
                     </div>
                     <div className="arrow">➔</div>
                     <div className="temp after">
                        <span>{results.simulation.after_temperature.toFixed(2)}°C</span>
                        <label>After</label>
                     </div>
                   </div>
                   <div className="reduction">
                     Potential Reduction: <strong>{results.simulation.temperature_reduction.toFixed(2)}°C</strong>
                   </div>
                 </div>

                 <div className="card budget-card">
                   <h3>Optimized Budget Allocation</h3>
                   <div className="total-budget-display">
                     <span className="label">Total Budget:</span>
                     <span className="value">₹ {formData.budget.toLocaleString('en-IN')}</span>
                   </div>
                   <ul className="allocation-list">
                     <li>
                        <span className="item-name">Trees</span>
                        <span className="item-count">{results.budget_plan.Trees} units</span>
                     </li>
                     <li>
                        <span className="item-name">Cool Roofs</span>
                        <span className="item-count">{results.budget_plan["Cool Roofs"]} sq.m</span>
                     </li>
                     <li>
                        <span className="item-name">Green Corridors</span>
                        <span className="item-count">{results.budget_plan["Green Corridor"]} units</span>
                     </li>
                   </ul>
                   <div className="total-cooling">
                     Expected Cooling Impact: {results.expected_cooling.toFixed(2)}°C
                   </div>
                 </div>

                 <div className="card recommendations-card full-width">
                   <h3>Key Recommendations</h3>
                   <ul className="rec-list">
                     {results.recommendations.map((rec, idx) => (
                       <li key={idx}>{rec}</li>
                     ))}
                   </ul>
                 </div>
              </div>
            )}
          </section>
       </main>
    </div>
  );
}

export default App;
