# MHOpen Quickstart

Go from clone to your first API call in under 15 minutes.

## Prerequisites

- Docker and Docker Compose installed
- An Anthropic API key (optional — needed only for LLM summaries)

## Step 1: Clone and Enter the Project

```bash
git clone https://github.com/panasheflf/MavaraCEOwork.git
cd MavaraCEOwork/mhopen
```

## Step 2: Configure Environment

```bash
cp .env.example .env
```

Edit `.env` and add your Anthropic API key:

```
ANTHROPIC_API_KEY=sk-ant-your-actual-key-here
```

> Skip this step if you only need search results without LLM summaries.

## Step 3: Seed Sample Data

The corpus starts empty. Add the 5 built-in sample research documents:

```bash
python corpus/seed.py
```

This creates 5 text files in `corpus/raw/` covering menstrual cycle basics, PCOS, endometriosis, menstrual equity, and puberty/menarche research.

## Step 4: Start the Backend

```bash
docker-compose up --build
```

The API will be available at http://localhost:8000. This takes about 2-3 minutes on first run (downloading embedding models).

Verify it's running:

```bash
curl http://localhost:8000/health
# Should return: {"status":"ok","service":"mhopen-api"}
```

## Step 5: Register for an API Key

```bash
curl -X POST http://localhost:8000/keys/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "you@example.com",
    "name": "Your Name",
    "affiliation": "Your Organization",
    "intended_use": "Hackathon project"
  }'
```

Response includes your API key. Save it — it cannot be retrieved later.

## Step 6: Query the Research Corpus

```bash
curl -X POST http://localhost:8000/query \
  -H "Content-Type: application/json" \
  -H "X-API-Key: mhopen-your-key" \
  -d '{
    "question": "What research exists on PCOS and fertility?",
    "top_k": 5,
    "mode": "plain",
    "include_summary": true
  }'
```

You'll get back matching research chunks with relevance scores and, if your Anthropic key is set, a plain-language summary.

## Step 7: Try the Example Apps

In a separate terminal, set your API key as an environment variable:

```bash
export MHOPEN_API_KEY=mhopen-your-key
```

Run any of the three examples:

```bash
# Research Assistant — ask questions, get plain-language answers
python examples/research-assistant/app.py

# Symptom Mapper — input symptoms, get relevant research
python examples/symptom-mapper/app.py

# Gap Finder — identify what research exists and what's missing
python examples/gap-finder/app.py
```

## Step 8 (Optional): Start the Frontend

```bash
cd frontend
npm install
npm run dev
```

Visit http://localhost:3000 for the web interface with:
- Live query demo
- API key registration
- Full API documentation
- Hackathon challenge briefs

## Troubleshooting

**Docker build fails:** Ensure Docker is running and you have at least 4GB of free memory.

**No search results:** Make sure you ran `python corpus/seed.py` before starting Docker, so sample data is in the corpus.

**Summary not working:** Check that `ANTHROPIC_API_KEY` is set correctly in your `.env` file.

**Frontend can't connect:** Ensure the API is running on port 8000 and `NEXT_PUBLIC_API_URL=http://localhost:8000` is set.

## Next Steps

- Read the [full API documentation](http://localhost:8000/docs)
- Check out the [hackathon challenges](http://localhost:3000/hackathon)
- Add your own research PDFs to `corpus/raw/` and re-run `docker-compose up --build`
- Build something that matters for menstrual health
