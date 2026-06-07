#!/usr/bin/env python3
"""
MHOpen Gap Finder
Identify what research exists and what is missing for a given geography and topic.
"""

import os
import sys
import requests

API_BASE = os.getenv("MHOPEN_API_URL", "http://localhost:8000")
API_KEY = os.getenv("MHOPEN_API_KEY", "")


def get_corpus_stats() -> dict:
    response = requests.get(
        f"{API_BASE}/corpus/stats",
        headers={"X-API-Key": API_KEY},
    )
    response.raise_for_status()
    return response.json()


def get_sources() -> list:
    response = requests.get(
        f"{API_BASE}/corpus/sources",
        headers={"X-API-Key": API_KEY},
    )
    response.raise_for_status()
    return response.json()


def search_research(query: str) -> dict:
    response = requests.post(
        f"{API_BASE}/query",
        headers={"X-API-Key": API_KEY, "Content-Type": "application/json"},
        json={"question": query, "top_k": 10, "mode": "research", "include_summary": False},
    )
    response.raise_for_status()
    return response.json()


def analyze_gaps(geography: str, topic: str) -> dict:
    query = f"What research exists on {topic} in {geography}?"
    results = search_research(query)

    sources = get_sources()
    stats = get_corpus_stats()

    geography_lower = geography.lower()
    topic_lower = topic.lower()

    relevant_sources = []
    for src in sources:
        geo = (src.get("geography") or "").lower()
        title = (src.get("title") or "").lower()
        if geography_lower in geo or geography_lower in title:
            relevant_sources.append(src)

    topic_relevant = []
    for r in results.get("results", []):
        meta = r.get("metadata", {})
        title = (meta.get("title") or "").lower()
        topics = (meta.get("topics") or "").lower()
        if topic_lower in title or topic_lower in topics:
            topic_relevant.append(r)

    return {
        "geography": geography,
        "topic": topic,
        "total_corpus_docs": stats["total_documents"],
        "total_corpus_chunks": stats["total_chunks"],
        "geography_specific_docs": len(relevant_sources),
        "topic_specific_results": len(topic_relevant),
        "top_results": results.get("results", [])[:5],
        "all_sources": sources,
    }


def main():
    if not API_KEY:
        print("Error: Set MHOPEN_API_KEY environment variable.")
        print("  export MHOPEN_API_KEY=mhopen-your-key-here")
        sys.exit(1)

    print("=" * 60)
    print("  MHOpen Gap Finder")
    print("  Identify research coverage and gaps by region and topic")
    print("=" * 60)
    print()

    while True:
        geography = input("Geography (e.g., 'Sub-Saharan Africa', or 'quit'): ").strip()
        if geography.lower() in ("quit", "exit", "q"):
            break
        if not geography:
            continue

        topic = input("Topic (e.g., 'menstrual hygiene management'): ").strip()
        if not topic:
            continue

        print(f"\nAnalyzing research on '{topic}' in '{geography}'...\n")

        try:
            analysis = analyze_gaps(geography, topic)
        except requests.RequestException as e:
            print(f"API error: {e}\n")
            continue

        print("CORPUS OVERVIEW")
        print("-" * 40)
        print(f"  Total documents:    {analysis['total_corpus_docs']}")
        print(f"  Total chunks:       {analysis['total_corpus_chunks']}")
        print(f"  Region-specific:    {analysis['geography_specific_docs']}")
        print(f"  Topic-relevant:     {analysis['topic_specific_results']}")
        print()

        if analysis["geography_specific_docs"] == 0:
            print(f"  GAP IDENTIFIED: No documents specifically about '{geography}' in the corpus.")
            print()

        if analysis["topic_specific_results"] == 0:
            print(f"  GAP IDENTIFIED: No results found specifically matching '{topic}'.")
            print()

        if analysis["top_results"]:
            print("CLOSEST MATCHES")
            print("-" * 40)
            for i, r in enumerate(analysis["top_results"], 1):
                meta = r.get("metadata", {})
                title = meta.get("title", "Unknown")
                year = meta.get("year", "n.d.")
                score = round(r.get("score", 0) * 100)
                print(f"  [{i}] {title} ({year}) — {score}% relevance")
            print()

        print("RECOMMENDATION")
        print("-" * 40)
        if analysis["geography_specific_docs"] < 3:
            print(f"  This region is under-researched. Consider conducting new studies on")
            print(f"  '{topic}' in {geography}. Community data collection may be needed.")
        elif analysis["topic_specific_results"] < 3:
            print(f"  Some regional research exists but '{topic}' coverage is limited.")
            print(f"  Targeted literature reviews or primary research may fill this gap.")
        else:
            print(f"  Moderate research coverage exists. Review the matched sources above")
            print(f"  and identify specific sub-topics that remain unstudied.")
        print()


if __name__ == "__main__":
    main()
