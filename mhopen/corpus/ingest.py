import os
import sys
import json
import uuid
import re
from pathlib import Path

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "api"))

CHUNK_SIZE = 512
CHUNK_OVERLAP = 50


def extract_text_from_file(path: str) -> str:
    if path.endswith(".pdf"):
        from pypdf import PdfReader
        reader = PdfReader(path)
        text_parts = []
        for page in reader.pages:
            text = page.extract_text()
            if text:
                text_parts.append(text)
        return "\n".join(text_parts)
    else:
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            return f.read()


def clean_text(text: str) -> str:
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def split_into_chunks(text: str) -> list[str]:
    words = text.split()
    if len(words) <= CHUNK_SIZE:
        return [text] if text else []

    chunks = []
    start = 0
    while start < len(words):
        end = min(start + CHUNK_SIZE, len(words))
        chunk_words = words[start:end]
        chunk_text = " ".join(chunk_words)

        if end < len(words):
            period_idx = chunk_text.rfind(".")
            if period_idx > CHUNK_SIZE * 0.5:
                chunk_text = chunk_text[: period_idx + 1]

        chunks.append(chunk_text.strip())
        start = end - CHUNK_OVERLAP

    return [c for c in chunks if c]


def ingest():
    from sentence_transformers import SentenceTransformer
    import chromadb
    from chromadb.config import Settings

    raw_dir = Path(__file__).parent / "raw"
    persist_dir = Path(__file__).parent / "embeddings"

    files = list(raw_dir.glob("*.pdf")) + list(raw_dir.glob("*.txt"))
    if not files:
        print("No files in corpus/raw/. Run seed.py first.")
        return

    print(f"Processing {len(files)} files...")

    model = SentenceTransformer(os.getenv("EMBEDDING_MODEL", "all-MiniLM-L6-v2"))

    client = chromadb.Client(Settings(
        chroma_db_impl="duckdb+parquet",
        persist_directory=str(persist_dir),
        anonymized_telemetry=False,
    ))
    collection = client.get_or_create_collection(
        name="mhopen_corpus",
        metadata={"hnsw:space": "cosine"},
    )

    total_chunks = 0
    doc_count = 0

    for file_path in files:
        print(f"  Processing: {file_path.name}")
        raw_text = extract_text_from_file(str(file_path))
        if not raw_text or not raw_text.strip():
            print(f"    Skipped (empty)")
            continue

        cleaned = clean_text(raw_text)
        chunks = split_into_chunks(cleaned)
        if not chunks:
            continue

        embeddings = model.encode(chunks, show_progress_bar=False).tolist()

        ids = [f"{file_path.stem}_{uuid.uuid4().hex[:8]}" for _ in chunks]
        metadatas = [
            {
                "title": file_path.stem.replace("_", " ").replace("-", " ").title(),
                "authors": "Unknown",
                "year": 2024,
                "doi": "",
                "journal": "",
                "geography": "",
                "demographic": "",
                "topics": "",
                "language": "en",
                "source_file": file_path.name,
                "chunk_index": i,
                "total_chunks": len(chunks),
            }
            for i in range(len(chunks))
        ]

        collection.add(ids=ids, documents=chunks, embeddings=embeddings, metadatas=metadatas)
        total_chunks += len(chunks)
        doc_count += 1
        print(f"    Added {len(chunks)} chunks")

    stats_path = Path(__file__).parent / "corpus-stats.json"
    with open(stats_path, "w") as f:
        json.dump({"total_documents": doc_count, "total_chunks": total_chunks}, f, indent=2)

    print(f"\nDone: {doc_count} docs, {total_chunks} chunks")


if __name__ == "__main__":
    ingest()
