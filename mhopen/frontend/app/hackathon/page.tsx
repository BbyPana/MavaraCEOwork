export default function Hackathon() {
  const challenges = [
    {
      title: "Research Gap Finder",
      subtitle: "Identify what we don't know",
      description: "Build a tool that takes a geography and topic, then analyzes the MHOpen corpus to identify what research exists and, critically, what research is missing. The tool should produce a structured 'gap report' that researchers and funders can use to prioritize new studies.",
      skills: "Data analysis, NLP, visualization",
      apiEndpoints: ["POST /query", "GET /corpus/stats", "GET /corpus/sources"],
      deliverables: [
        "Web app or CLI tool that accepts geography + topic inputs",
        "Structured gap analysis report output",
        "Visualization of research coverage vs. gaps",
        "Recommendations for future research directions"
      ],
      impact: "Helps direct limited research funding toward the most under-studied areas of menstrual health."
    },
    {
      title: "Clinical Symptom Bridge",
      subtitle: "Connect symptoms to evidence",
      description: "Create an application where clinicians or patients can input menstrual symptoms and receive relevant research findings in accessible language. The tool should bridge the gap between clinical presentation and the published evidence base, helping both providers and patients make informed decisions.",
      skills: "Healthcare UX, plain language processing, API integration",
      apiEndpoints: ["POST /query (with mode: 'plain')"],
      deliverables: [
        "Symptom input interface (web or mobile)",
        "Research retrieval with plain-language summaries",
        "Source citations for every claim",
        "Disclaimers and appropriate medical guidance"
      ],
      impact: "Makes menstrual health research accessible to patients and supports evidence-based clinical conversations."
    },
    {
      title: "Community Data Collection Protocol",
      subtitle: "Empower communities to contribute",
      description: "Design a system that allows community health workers and researchers in low-resource settings to collect, structure, and contribute menstrual health data back into a research corpus. The protocol should handle offline data collection, data quality validation, and ethical considerations around consent and privacy.",
      skills: "Mobile development, data engineering, research ethics",
      apiEndpoints: ["POST /query", "GET /corpus/stats"],
      deliverables: [
        "Mobile-friendly data collection form",
        "Offline-capable data capture mechanism",
        "Data validation and quality scoring system",
        "Ethical review framework and consent templates",
        "Integration pathway with the MHOpen corpus"
      ],
      impact: "Addresses the critical shortage of menstrual health data from low- and middle-income countries."
    }
  ];

  return (
    <div className="py-12">
      <h1 className="text-3xl font-bold mb-2">Hackathon Challenge Briefs</h1>
      <p className="text-gray-600 mb-8">
        Three challenge tracks using the MHOpen API. Build solutions that advance menstrual health research and access.
      </p>

      <div className="space-y-8">
        {challenges.map((c, i) => (
          <section key={i} className="bg-white border rounded-xl p-8">
            <div className="flex items-start justify-between mb-4">
              <div>
                <span className="text-xs bg-primary-100 text-primary-700 px-2 py-1 rounded font-medium">Track {i + 1}</span>
                <h2 className="text-2xl font-bold mt-2">{c.title}</h2>
                <p className="text-primary-600 font-medium">{c.subtitle}</p>
              </div>
            </div>

            <p className="text-gray-600 mb-6">{c.description}</p>

            <div className="grid grid-cols-1 md:grid-cols-3 gap-4 mb-6">
              <div className="bg-gray-50 rounded-lg p-4">
                <h3 className="font-medium text-sm mb-2">Skills Needed</h3>
                <p className="text-sm text-gray-600">{c.skills}</p>
              </div>
              <div className="bg-gray-50 rounded-lg p-4">
                <h3 className="font-medium text-sm mb-2">API Endpoints</h3>
                <ul className="text-sm text-gray-600 space-y-1">
                  {c.apiEndpoints.map((ep, j) => <li key={j}><code>{ep}</code></li>)}
                </ul>
              </div>
              <div className="bg-gray-50 rounded-lg p-4">
                <h3 className="font-medium text-sm mb-2">Impact</h3>
                <p className="text-sm text-gray-600">{c.impact}</p>
              </div>
            </div>

            <div>
              <h3 className="font-medium mb-2">Deliverables</h3>
              <ul className="list-disc list-inside text-sm text-gray-600 space-y-1">
                {c.deliverables.map((d, j) => <li key={j}>{d}</li>)}
              </ul>
            </div>
          </section>
        ))}
      </div>
    </div>
  );
}
