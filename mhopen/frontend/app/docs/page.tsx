export default function Docs() {
  return (
    <div className="py-12">
      <h1 className="text-3xl font-bold mb-2">API Documentation</h1>
      <p className="text-gray-600 mb-8">Complete reference for the MHOpen Research API.</p>

      <div className="space-y-8">
        <section className="bg-white border rounded-xl p-6">
          <h2 className="text-xl font-semibold mb-3">Base URL</h2>
          <code className="block bg-gray-100 rounded p-3 text-sm">https://api.mhopen.org</code>
          <p className="text-sm text-gray-500 mt-2">For local development: http://localhost:8000</p>
        </section>

        <section className="bg-white border rounded-xl p-6">
          <h2 className="text-xl font-semibold mb-3">Authentication</h2>
          <p className="text-sm text-gray-600 mb-3">Include your API key in the <code>X-API-Key</code> header for all requests except registration.</p>
          <code className="block bg-gray-100 rounded p-3 text-sm">X-API-Key: mhopen-your-key-here</code>
        </section>

        <section className="bg-white border rounded-xl p-6">
          <h2 className="text-xl font-semibold mb-4">POST /query</h2>
          <p className="text-sm text-gray-600 mb-4">Search the research corpus with a natural language question.</p>

          <h3 className="font-medium mb-2">Request Body</h3>
          <table className="w-full text-sm mb-4 border">
            <thead className="bg-gray-50"><tr><th className="border p-2 text-left">Field</th><th className="border p-2 text-left">Type</th><th className="border p-2 text-left">Default</th><th className="border p-2 text-left">Description</th></tr></thead>
            <tbody>
              <tr><td className="border p-2">question</td><td className="border p-2">string</td><td className="border p-2">required</td><td className="border p-2">Natural language research question</td></tr>
              <tr><td className="border p-2">top_k</td><td className="border p-2">integer</td><td className="border p-2">5</td><td className="border p-2">Number of results to return (1-20)</td></tr>
              <tr><td className="border p-2">mode</td><td className="border p-2">string</td><td className="border p-2">"research"</td><td className="border p-2">"research" for technical, "plain" for accessible language</td></tr>
              <tr><td className="border p-2">include_summary</td><td className="border p-2">boolean</td><td className="border p-2">false</td><td className="border p-2">Include LLM-generated summary</td></tr>
            </tbody>
          </table>

          <h3 className="font-medium mb-2">Example Request</h3>
          <pre className="bg-gray-900 text-green-400 rounded p-4 text-xs overflow-x-auto">{`curl -X POST https://api.mhopen.org/query \\
  -H "Content-Type: application/json" \\
  -H "X-API-Key: mhopen-your-key" \\
  -d '{
    "question": "What research exists on PCOS and fertility?",
    "top_k": 5,
    "mode": "plain",
    "include_summary": true
  }'`}</pre>

          <h3 className="font-medium mt-4 mb-2">Response</h3>
          <pre className="bg-gray-900 text-green-400 rounded p-4 text-xs overflow-x-auto">{`{
  "question": "What research exists on PCOS and fertility?",
  "results": [
    {
      "chunk_id": "pcos_review_abc123",
      "text": "For those seeking fertility, letrozole has emerged...",
      "score": 0.8734,
      "metadata": {
        "title": "PCOS Research Review",
        "authors": "Unknown",
        "year": 2024,
        "journal": ""
      }
    }
  ],
  "summary": "Research on PCOS and fertility shows that letrozole is now preferred...",
  "total_results": 5
}`}</pre>
        </section>

        <section className="bg-white border rounded-xl p-6">
          <h2 className="text-xl font-semibold mb-4">POST /keys/register</h2>
          <p className="text-sm text-gray-600 mb-4">Register for a free API key. No authentication required.</p>

          <h3 className="font-medium mb-2">Request Body</h3>
          <table className="w-full text-sm mb-4 border">
            <thead className="bg-gray-50"><tr><th className="border p-2 text-left">Field</th><th className="border p-2 text-left">Type</th><th className="border p-2 text-left">Description</th></tr></thead>
            <tbody>
              <tr><td className="border p-2">email</td><td className="border p-2">string</td><td className="border p-2">Your email address</td></tr>
              <tr><td className="border p-2">name</td><td className="border p-2">string</td><td className="border p-2">Your name</td></tr>
              <tr><td className="border p-2">affiliation</td><td className="border p-2">string</td><td className="border p-2">University, organization, or Independent</td></tr>
              <tr><td className="border p-2">intended_use</td><td className="border p-2">string</td><td className="border p-2">How you plan to use the API</td></tr>
            </tbody>
          </table>

          <h3 className="font-medium mb-2">Example Request</h3>
          <pre className="bg-gray-900 text-green-400 rounded p-4 text-xs overflow-x-auto">{`curl -X POST https://api.mhopen.org/keys/register \\
  -H "Content-Type: application/json" \\
  -d '{
    "email": "researcher@uni.edu",
    "name": "Jane Doe",
    "affiliation": "University of Example",
    "intended_use": "Building a menstrual health research tool"
  }'`}</pre>
        </section>

        <section className="bg-white border rounded-xl p-6">
          <h2 className="text-xl font-semibold mb-4">GET /corpus/stats</h2>
          <p className="text-sm text-gray-600 mb-4">Returns statistics about the research corpus. Requires API key.</p>
          <pre className="bg-gray-900 text-green-400 rounded p-4 text-xs overflow-x-auto">{`{
  "total_documents": 5,
  "total_chunks": 42,
  "date_range": {"earliest": 2024, "latest": 2024},
  "geographies": ["Global", "Sub-Saharan Africa"],
  "known_gaps": [],
  "corpus_version": "v0.1"
}`}</pre>
        </section>

        <section className="bg-white border rounded-xl p-6">
          <h2 className="text-xl font-semibold mb-4">GET /corpus/sources</h2>
          <p className="text-sm text-gray-600 mb-4">Returns all source documents in the corpus with metadata. Requires API key.</p>
          <pre className="bg-gray-900 text-green-400 rounded p-4 text-xs overflow-x-auto">{`{
  "sources": [
    {
      "title": "PCOS Research Review",
      "authors": "Unknown",
      "year": 2024,
      "journal": null,
      "geography": null,
      "chunk_count": 8
    }
  ],
  "total": 5
}`}</pre>
        </section>
      </div>
    </div>
  );
}
