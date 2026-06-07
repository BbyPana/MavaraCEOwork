#!/usr/bin/env python3
"""
MHOpen Symptom Mapper
Input menstrual symptoms and get relevant research findings.
"""

import os
import sys
import requests

API_BASE = os.getenv("MHOPEN_API_URL", "http://localhost:8000")
API_KEY = os.getenv("MHOPEN_API_KEY", "")


SYMPTOM_QUERIES = {
    "pain": "menstrual pain dysmenorrhea treatment management",
    "heavy bleeding": "heavy menstrual bleeding menorrhagia treatment",
    "irregular periods": "irregular menstrual cycles oligomenorrhea causes",
    "missed periods": "amenorrhea absent menstruation causes diagnosis",
    "bloating": "menstrual bloating water retention premenstrual symptoms",
    "mood changes": "premenstrual mood changes PMS depression anxiety",
    "fatigue": "menstrual fatigue tiredness energy levels",
    "headache": "menstrual migraine headache hormones",
    "acne": "menstrual acne hormonal skin breakouts",
    "cramps": "menstrual cramps pelvic pain uterine contractions",
}


def search_by_symptoms(symptoms: list[str]) -> dict:
    query_parts = []
    for symptom in symptoms:
        if symptom.lower() in SYMPTOM_QUERIES:
            query_parts.append(SYMPTOM_QUERIES[symptom.lower()])
        else:
            query_parts.append(symptom)

    question = "What research exists on: " + "; ".join(query_parts) + "?"

    response = requests.post(
        f"{API_BASE}/query",
        headers={"X-API-Key": API_KEY, "Content-Type": "application/json"},
        json={"question": question, "top_k": 8, "mode": "plain", "include_summary": True},
    )
    response.raise_for_status()
    return response.json()


def main():
    if not API_KEY:
        print("Error: Set MHOPEN_API_KEY environment variable.")
        print("  export MHOPEN_API_KEY=mhopen-your-key-here")
        sys.exit(1)

    print("=" * 60)
    print("  MHOpen Symptom Mapper")
    print("  Input symptoms, get relevant research")
    print("=" * 60)
    print()
    print("Available symptoms:")
    for s in SYMPTOM_QUERIES:
        print(f"  - {s}")
    print()

    while True:
        raw = input("Enter symptoms (comma-separated, or 'quit'): ").strip()
        if raw.lower() in ("quit", "exit", "q"):
            break
        if not raw:
            continue

        symptoms = [s.strip() for s in raw.split(",") if s.strip()]
        print(f"\nSearching for research on: {', '.join(symptoms)}\n")

        try:
            data = search_by_symptoms(symptoms)
        except requests.RequestException as e:
            print(f"API error: {e}\n")
            continue

        if data.get("summary"):
            print("RESEARCH SUMMARY")
            print("-" * 40)
            print(data["summary"])
            print()

        if data.get("results"):
            print(f"RELEVANT STUDIES ({len(data['results'])} results)")
            print("-" * 40)
            for i, r in enumerate(data["results"], 1):
                meta = r.get("metadata", {})
                title = meta.get("title", "Unknown")
                year = meta.get("year", "n.d.")
                score = round(r.get("score", 0) * 100)
                print(f"  [{i}] {title} ({year}) — {score}% match")
                print(f"      {r['text'][:200]}...")
                print()
        else:
            print("No relevant research found for these symptoms.\n")


if __name__ == "__main__":
    main()
