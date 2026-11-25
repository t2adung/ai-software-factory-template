import React, { useState } from 'react';
import { createRoot } from 'react-dom/client';
import './style.css';

function PricingPlanner() {
  const [seats, setSeats] = useState('10');
  const [status, setStatus] = useState('');
  const [busy, setBusy] = useState(false);

  async function calculate(event) {
    event.preventDefault();
    setBusy(true);
    setStatus('Calculating…');
    try {
      const response = await fetch('/api/quote?' + new URLSearchParams({ seats }));
      const result = await response.json();
      if (!response.ok) {
        setStatus(result.error ?? 'Could not calculate a quote.');
        return;
      }
      const price = new Intl.NumberFormat('en-US', { style: 'currency', currency: 'USD' });
      setStatus(price.format(result.monthlyCents / 100) + ' per month');
    } catch {
      setStatus('Could not calculate a quote. Try again.');
    } finally {
      setBusy(false);
    }
  }

  return (
    <main>
      <h1>Team pricing planner</h1>
      <p>Estimate the monthly cost for up to 100 seats.</p>
      <form onSubmit={calculate}>
        <label htmlFor="seats">Team seats</label>
        <input id="seats" type="number" min="1" max="100" required value={seats}
          onChange={(event) => { setSeats(event.target.value); setStatus(''); }} disabled={busy} />
        <button disabled={busy}>Calculate price</button>
      </form>
      <p role="status">{status}</p>
    </main>
  );
}

createRoot(document.querySelector('#app')).render(<PricingPlanner />);
