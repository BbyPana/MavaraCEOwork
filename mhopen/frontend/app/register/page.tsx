'use client';

import { useState } from 'react';

export default function Register() {
  const [form, setForm] = useState({ email: '', name: '', affiliation: '', intended_use: '' });
  const [result, setResult] = useState<any>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    setLoading(true);
    setError('');
    try {
      const res = await fetch(`${process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'}/keys/register`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(form),
      });
      const data = await res.json();
      if (res.ok) {
        setResult(data);
      } else {
        setError(data.detail || 'Registration failed');
      }
    } catch {
      setError('Could not connect to API. Is the backend running?');
    }
    setLoading(false);
  };

  if (result) {
    return (
      <div className="max-w-lg mx-auto py-12">
        <div className="bg-green-50 border border-green-200 rounded-xl p-8 text-center">
          <h2 className="text-2xl font-bold text-green-800 mb-4">API Key Created!</h2>
          <p className="text-sm text-gray-600 mb-4">Welcome, {result.name}. Your API key is:</p>
          <code className="block bg-white border rounded-lg p-4 text-sm font-mono break-all mb-4">{result.api_key}</code>
          <p className="text-xs text-red-600 mb-6">Save this key now. It cannot be retrieved later.</p>
          <a href="/docs" className="bg-primary-600 text-white px-6 py-2 rounded-lg font-medium hover:bg-primary-700">
            View API Docs
          </a>
        </div>
      </div>
    );
  }

  return (
    <div className="max-w-lg mx-auto py-12">
      <h1 className="text-3xl font-bold mb-2">Register for API Access</h1>
      <p className="text-gray-600 mb-8">Get a free API key to query menstrual health research.</p>
      <form onSubmit={handleSubmit} className="space-y-4">
        <div>
          <label className="block text-sm font-medium mb-1">Name</label>
          <input type="text" required value={form.name} onChange={(e) => setForm({ ...form, name: e.target.value })}
            className="w-full border rounded-lg px-4 py-2" />
        </div>
        <div>
          <label className="block text-sm font-medium mb-1">Email</label>
          <input type="email" required value={form.email} onChange={(e) => setForm({ ...form, email: e.target.value })}
            className="w-full border rounded-lg px-4 py-2" />
        </div>
        <div>
          <label className="block text-sm font-medium mb-1">Affiliation</label>
          <input type="text" required value={form.affiliation} onChange={(e) => setForm({ ...form, affiliation: e.target.value })}
            placeholder="University, organization, or Independent"
            className="w-full border rounded-lg px-4 py-2" />
        </div>
        <div>
          <label className="block text-sm font-medium mb-1">Intended Use</label>
          <textarea required value={form.intended_use} onChange={(e) => setForm({ ...form, intended_use: e.target.value })}
            placeholder="e.g. Building a symptom checker app for a hackathon"
            className="w-full border rounded-lg px-4 py-2 h-24" />
        </div>
        {error && <p className="text-red-600 text-sm">{error}</p>}
        <button type="submit" disabled={loading}
          className="w-full bg-primary-600 text-white py-3 rounded-lg font-medium hover:bg-primary-700 disabled:opacity-50">
          {loading ? 'Creating...' : 'Get API Key'}
        </button>
      </form>
    </div>
  );
}
