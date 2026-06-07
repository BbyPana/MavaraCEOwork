import os
import json
import uuid
import re
from pathlib import Path
from pypdf import PdfReader
from chromadb.config import Settings
import chromadb


RAW_DIR = os.getenv("CORPUS_RAW_DIR", "./corpus/raw")
PROCESSED_DIR = os.getenv("CORPUS_PROCESSED_DIR", "./corpus/processed")
PERSIST_DIR = os.getenv("CHROMA_PERSIST_DIR", "./corpus/embeddings")
MODEL_NAME = os.getenv("EMBEDDING_MODEL", "all-MiniLM-L6-v2")

CHUNK_SIZE = 512
CHUNK_OVERLAP = 50


def extract_text_from_pdf(path: str) -> str:
    reader = PdfReader(path)
    text_parts = []
    for page in reader.pages:
        text = page.extract_text()
        if text:
            text_parts.append(text)
    return "\n".join(text_parts)


def extract_text_from_file(path: str) -> str:
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()


def clean_text(text: str) -> str:
    text = re.sub(r"\s+", " ", text)
    text = re.sub(r"[^\w\s.,;:!?()\-\"'/]", "", text)
    return text.strip()


def split_into_chunks(text: str, chunk_size: int = CHUNK_SIZE, overlap: int = CHUNK_OVERLAP) -> list[str]:
    words = text.split()
    if len(words) <= chunk_size:
        return [text] if text else []

    chunks = []
    start = 0
    while start < len(words):
        end = start + chunk_size
        chunk_words = words[start:end]
        chunk_text = " ".join(chunk_words)

        if end < len(words):
            period_idx = chunk_text.rfind(".")
            if period_idx > chunk_size * 0.5:
                chunk_text = chunk_text[: period_idx + 1]
                chunk_words_actual = chunk_text.split()
                end = start + len(chunk_words_actual)

        chunks.append(chunk_text.strip())
        start = end - overlap

    return [c for c in chunks if c]


def ingest_corpus():
    from sentence_transformers import SentenceTransformer

    raw_path = Path(RAW_DIR)
    processed_path = Path(PROCESSED_DIR)

    raw_path.mkdir(parents=True, exist_ok=True)
    processed_path.mkdir(parents=True, exist_ok=True)

    files = list(raw_path.glob("*.pdf")) + list(raw_path.glob("*.txt"))
    if not files:
        print("No files found in corpus/raw/. Add PDF or TXT files and run again.")
        return

    print(f"Found {len(files)} files to process.")

    model = SentenceTransformer(MODEL_NAME)

    client = chromadb.Client(Settings(
        chroma_db_impl="duckdb+parquet",
        persist_directory=PERSIST_DIR,
        anonymized_telemetry=False,
    ))
    collection = client.get_or_create_collection(
        name="mhopen_corpus",
        metadata={"hnsw:space": "cosine"},
    )

    total_chunks = 0
    doc_count = 0

    for file_path in files:
        print(f"Processing: {file_path.name}")

        if file_path.suffix == ".pdf":
            raw_text = extract_text_from_pdf(str(file_path))
        else:
            raw_text = extract_text_from_file(str(file_path))

        if not raw_text or not raw_text.strip():
            print(f"  Skipped (no text extracted)")
            continue

        cleaned = clean_text(raw_text)
        chunks = split_into_chunks(cleaned)

        if not chunks:
            print(f"  Skipped (no chunks)")
            continue

        embeddings = model.encode(chunks, show_progress_bar=False).tolist()

        ids = []
        metadatas = []
        for i in range(len(chunks)):
            chunk_id = f"{file_path.stem}_{uuid.uuid4().hex[:8]}"
            ids.append(chunk_id)
            metadatas.append({
                "title": file_path.stem.replace("_", " ").replace("-", " ").title(),
                "authors": "Unknown",
                "year": 2024,
                "doi": "",
                "source_url": "",
                "journal": "",
                "geography": "",
                "demographic": "",
                "topics": "",
                "language": "en",
                "source_file": file_path.name,
                "chunk_index": i,
                "total_chunks": len(chunks),
            })

        collection.add(
            ids=ids,
            documents=chunks,
            embeddings=embeddings,
            metadatas=metadatas,
        )

        total_chunks += len(chunks)
        doc_count += 1
        print(f"  Added {len(chunks)} chunks")

        processed_file = processed_path / file_path.name
        with open(processed_file, "w", encoding="utf-8") as f:
            f.write(cleaned)

    stats = {
        "total_documents": doc_count,
        "total_chunks": total_chunks,
        "corpus_version": os.getenv("CORPUS_VERSION", "v0.1"),
    }

    stats_path = Path(PROCESSED_DIR).parent / "corpus-stats.json"
    with open(stats_path, "w") as f:
        json.dump(stats, f, indent=2)

    print(f"\nIngestion complete: {doc_count} documents, {total_chunks} chunks")
    print(f"Stats saved to {stats_path}")


if __name__ == "__main__":
    ingest_corpus()
