import { useState, useEffect } from 'react';

function App() {
  const [shoutouts, setShoutouts] = useState([]);
  const [form, setForm] = useState({ sender: '', receiver: '', message: '' });

  const fetchShoutouts = async () => {
    const res = await fetch('http://localhost:5000/api/shoutouts');
    const data = await res.json();
    setShoutouts(data);
  };

  useEffect(() => { fetchShoutouts(); }, []);

  const handleSubmit = async (e) => {
    e.preventDefault();
    await fetch('http://localhost:5000/api/shoutouts', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(form),
    });
    setForm({ sender: '', receiver: '', message: '' });
    fetchShoutouts();
  };

  return (
    <div style={{ padding: '40px', fontFamily: 'sans-serif', maxWidth: '800px', margin: 'auto' }}>
      <h1>Better Team Shoutouts</h1>
      <form onSubmit={handleSubmit} style={{ marginBottom: '40px' }}>
        <input placeholder="From" value={form.sender} onChange={e => setForm({...form, sender: e.target.value})} required style={{display:'block', marginBottom:'10px', width:'100%'}} />
        <input placeholder="To" value={form.receiver} onChange={e => setForm({...form, receiver: e.target.value})} required style={{display:'block', marginBottom:'10px', width:'100%'}} />
        <textarea placeholder="Message" value={form.message} onChange={e => setForm({...form, message: e.target.value})} required style={{display:'block', marginBottom:'10px', width:'100%'}} />
        <button type="submit">Send Shoutout</button>
      </form>
      <div>
        {shoutouts.map(s => (
          <div key={s.id} style={{ border: '1px solid #ddd', padding: '15px', borderRadius: '8px', marginBottom: '10px' }}>
            <p><strong>{s.sender}</strong> to <strong>{s.receiver}</strong></p>
            <p>{s.message}</p>
          </div>
        ))}
      </div>
    </div>
  );
}
export default App;