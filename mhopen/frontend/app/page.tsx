'use client';

import { useState } from 'react';

export default function Home() {
  const [question, setQuestion] = useState('');
  const [results, setResults] = useState<any[]>([]);
  const [summary, setSummary] = useState('');
  const [loading, setLoading] = useState(false);
  const [apiKey, setApiKey] = useState('');

  const handleSearch = async () => {
    if (!question.trim() || !apiKey.trim()) return;
    setLoading(true);
    setResults([]);
    setSummary('');
    try {
      const res = await fetch(`${process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'}/query`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', 'X-API-Key': apiKey },
        body: JSON.stringify({ question, top_k: 5, mode: 'plain', include_summary: true }),
      });
      const data = await res.json();
      setResults(data.results || []);
      setSummary(data.summary || '');
    } catch (err) {
      setSummary('Error connecting to API. Make sure the backend is running.');
    }
    setLoading(false);
  };

  return (
    <div>
      <section className="text-center py-16">
        <h1 className="text-4xl font-bold mb-4">Menstrual Health Research, Open to Everyone</h1>
        <p className="text-lg text-gray-600 max-w-2xl mx-auto mb-8">
          MHOpen is an open API platform that lets developers and researchers query a curated database
          of menstrual health research using plain language. No special syntax needed — just ask.
        </p>
        <a href="/register" className="bg-primary-600 text-white px-6 py-3 rounded-lg font-medium hover:bg-primary-700">
          Get Your Free API Key
        </a>
      </section>

      <section className="bg-white rounded-xl shadow-sm border p-8 mb-12">
        <h2 className="text-2xl font-semibold mb-4">Try It Now</h2>
        <div className="mb-4">
          <label className="block text-sm font-medium mb-1">Your API Key</label>
          <input
            type="text"
            value={apiKey}
            onChange={(e) => setApiKey(e.target.value)}
            placeholder="mhopen-..."
            className="w-full border rounded-lg px-4 py-2 text-sm"
          />
        </div>
        <div className="mb-4">
          <label className="block text-sm font-medium mb-1">Ask a research question</label>
          <input
            type="text"
            value={question}
            onChange={(e) => setQuestion(e.target.value)}
            onKeyDown={(e) => e.key === 'Enter' && handleSearch()}
            placeholder="e.g. What does research say about PCOS and insulin resistance?"
            className="w-full border rounded-lg px-4 py-3 text-base"
          />
        </div>
        <button
          onClick={handleSearch}
          disabled={loading}
          className="bg-primary-600 text-white px-6 py-2 rounded-lg font-medium hover:bg-primary-700 disabled:opacity-50"
        >
          {loading ? 'Searching...' : 'Search Research'}
        </button>

        {summary && (
          <div className="mt-6 p-4 bg-primary-50 rounded-lg border border-primary-200">
            <h3 className="font-semibold mb-2">Summary</h3>
            <p className="text-sm whitespace-pre-wrap">{summary}</p>
          </div>
        )}

        {results.length > 0 && (
          <div className="mt-6 space-y-4">
            <h3 className="font-semibold">Sources ({results.length})</h3>
            {results.map((r, i) => (
              <div key={i} className="border rounded-lg p-4">
                <div className="flex justify-between items-start mb-2">
                  <span className="text-sm font-medium">{r.metadata?.title || 'Unknown'}</span>
                  <span className="text-xs bg-primary-100 text-primary-700 px-2 py-1 rounded">
                    {Math.round(r.score * 100)}% match
                  </span>
                </div>
                <p className="text-sm text-gray-600 line-clamp-3">{r.text}</p>
              </div>
            ))}
          </div>
        )}
      </section>

      <section className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <div className="bg-white p-6 rounded-xl border shadow-sm">
          <h3 className="font-semibold text-lg mb-2">For Developers</h3>
          <p className="text-sm text-gray-600">Query research with a simple REST API. Get structured JSON responses with relevance scores and source metadata.</p>
        </div>
        <div className="bg-white p-6 rounded-xl border shadow-sm">
          <h3 className="font-semibold text-lg mb-2">For Researchers</h3>
          <p className="text-sm text-gray-600">Discover relevant studies across menstrual health topics. Identify gaps in the existing research landscape.</p>
        </div>
        <div className="bg-white p-6 rounded-xl border shadow-sm">
          <h3 className="font-semibold text-lg mb-2">For Everyone</h3>
          <p className="text-sm text-gray-600">No coding required. Use the web interface to search, or try one of our example apps built for specific use cases.</p>
        </div>
      </section>
    </div>
  );
}
