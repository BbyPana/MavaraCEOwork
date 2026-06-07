#!/usr/bin/env python3
"""
MHOpen Research Assistant
Ask questions about menstrual health research and get plain-language answers.
"""

import os
import sys
import requests

API_BASE = os.getenv("MHOPEN_API_URL", "http://localhost:8000")
API_KEY = os.getenv("MHOPEN_API_KEY", "")


def search_research(question: str) -> dict:
    response = requests.post(
        f"{API_BASE}/query",
        headers={"X-API-Key": API_KEY, "Content-Type": "application/json"},
        json={"question": question, "top_k": 5, "mode": "plain", "include_summary": True},
    )
    response.raise_for_status()
    return response.json()


def main():
    if not API_KEY:
        print("Error: Set MHOPEN_API_KEY environment variable.")
        print("  export MHOPEN_API_KEY=mhopen-your-key-here")
        sys.exit(1)

    print("=" * 60)
    print("  MHOpen Research Assistant")
    print("  Ask questions about menstrual health research")
    print("=" * 60)
    print()

    while True:
        question = input("Your question (or 'quit'): ").strip()
        if question.lower() in ("quit", "exit", "q"):
            break
        if not question:
            continue

        print("\nSearching...\n")
        try:
            data = search_research(question)
        except requests.RequestException as e:
            print(f"API error: {e}\n")
            continue

        if data.get("summary"):
            print("SUMMARY")
            print("-" * 40)
            print(data["summary"])
            print()

        if data.get("results"):
            print(f"SOURCES ({len(data['results'])} results)")
            print("-" * 40)
            for i, r in enumerate(data["results"], 1):
                meta = r.get("metadata", {})
                title = meta.get("title", "Unknown")
                year = meta.get("year", "n.d.")
                score = round(r.get("score", 0) * 100)
                print(f"  [{i}] {title} ({year}) — {score}% match")
                print(f"      {r['text'][:150]}...")
                print()
        else:
            print("No results found. Try rephrasing your question.\n")


if __name__ == "__main__":
    main()
