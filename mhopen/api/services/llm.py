import os
import anthropic


_client = None


def get_client() -> anthropic.Anthropic:
    global _client
    if _client is None:
        api_key = os.getenv("ANTHROPIC_API_KEY", "")
        if not api_key:
            raise ValueError("ANTHROPIC_API_KEY environment variable is required for summaries")
        _client = anthropic.Anthropic(api_key=api_key)
    return _client


def generate_summary(question: str, chunks: list[dict]) -> str:
    client = get_client()

    context_parts = []
    for i, chunk in enumerate(chunks, 1):
        meta = chunk.get("metadata", {})
        source_info = f"Source: {meta.get('title', 'Unknown')} ({meta.get('year', 'n.d.')})"
        context_parts.append(f"[{i}] {source_info}\n{chunk['text']}\n")

    context = "\n---\n".join(context_parts)

    prompt = f"""You are a menstrual health research assistant. Based on the following research excerpts, provide a clear, accessible summary that answers the user's question. Cite sources by number. Be accurate and note if the research is limited or if there are gaps.

USER QUESTION: {question}

RESEARCH EXCERPTS:
{context}

Provide a well-structured summary answering the question based on the research above. If the excerpts don't fully answer the question, say so clearly."""

    response = client.messages.create(
        model="claude-3-haiku-20240307",
        max_tokens=1024,
        messages=[{"role": "user", "content": prompt}],
    )
    return response.content[0].text


def generate_plain_summary(question: str, chunks: list[dict]) -> str:
    client = get_client()

    context_parts = []
    for i, chunk in enumerate(chunks, 1):
        meta = chunk.get("metadata", {})
        source_info = f"Source: {meta.get('title', 'Unknown')} ({meta.get('year', 'n.d.')})"
        context_parts.append(f"[{i}] {source_info}\n{chunk['text']}\n")

    context = "\n---\n".join(context_parts)

    prompt = f"""You are explaining menstrual health research to a non-expert audience. Using the research excerpts below, explain the answer in plain, simple language anyone can understand. Avoid jargon. Use analogies where helpful.

USER QUESTION: {question}

RESEARCH EXCERPTS:
{context}

Provide a clear, friendly explanation. If the research is limited or incomplete, mention that gently."""

    response = client.messages.create(
        model="claude-3-haiku-20240307",
        max_tokens=1024,
        messages=[{"role": "user", "content": prompt}],
    )
    return response.content[0].text
