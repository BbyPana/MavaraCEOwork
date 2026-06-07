# MHOpen

**Open menstrual health research, queryable by anyone.**

MHOpen is a free, open API platform that lets developers, researchers, and health workers query a curated database of menstrual health research using plain language. No special query syntax — just ask a question.

## Why MHOpen?

Menstrual health is chronically under-researched, especially in low- and middle-income countries. Existing research is scattered across journals, paywalled databases, and inaccessible formats. MHOpen changes this by:

- **Centralizing** menstrual health research in one searchable corpus
- **Making it accessible** — plain language queries, no technical expertise needed
- **Empowering developers** to build tools that bridge the gap between research and real-world impact
- **Identifying gaps** so funders and researchers can direct resources where they're needed most

## Quick Start

```bash
# 1. Clone the repository
git clone https://github.com/panasheflf/MavaraCEOwork.git
cd MavaraCEOwork/mhopen

# 2. Set up environment
cp .env.example .env
# Edit .env and add your ANTHROPIC_API_KEY

# 3. Seed sample data and start
docker-compose up --build
```

Once running, register for an API key:

```bash
curl -X POST http://localhost:8000/keys/register \
  -H "Content-Type: application/json" \
  -d '{"email":"you@example.com","name":"Your Name","affiliation":"Your Org","intended_use":"Hackathon project"}'
```

Then query research:

```bash
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -H "X-API-Key: mhopen-your-key" \
  -d '{"question":"What research exists on PCOS treatment?","mode":"plain","include_summary":true}'
```

## Documentation

- **[QUICKSTART.md](QUICKSTART.md)** — Zero to first API call in under 15 minutes
- **API Docs** — Full reference at http://localhost:8000/docs (Swagger UI)
- **Frontend** — http://localhost:3000 (register, search, and hackathon challenges)

## Tech Stack

| Component | Technology |
|-----------|------------|
| Backend | Python + FastAPI |
| Vector DB | ChromaDB (embedded) |
| Embeddings | sentence-transformers (all-MiniLM-L6-v2) |
| LLM | Anthropic Claude |
| Database | SQLite |
| Frontend | Next.js |
| Deployment | Docker Compose + Vercel |

## License

Open source. Use it to build things that matter.
