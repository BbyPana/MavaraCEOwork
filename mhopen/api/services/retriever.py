import os
import chromadb
from chromadb.config import Settings


_persist_dir = os.getenv("CHROMA_PERSIST_DIR", "./corpus/embeddings")
_client = None
_collection = None


def get_collection():
    global _client, _collection
    if _collection is None:
        _client = chromadb.Client(Settings(
            chroma_db_impl="duckdb+parquet",
            persist_directory=_persist_dir,
            anonymized_telemetry=False,
        ))
        _collection = _client.get_or_create_collection(
            name="mhopen_corpus",
            metadata={"hnsw:space": "cosine"},
        )
    return _collection


def query_corpus(embedding: list[float], top_k: int = 5) -> list[dict]:
    collection = get_collection()
    results = collection.query(
        query_embeddings=[embedding],
        n_results=top_k,
        include=["documents", "metadatas", "distances"],
    )
    formatted = []
    if results and results["documents"]:
        for i, doc in enumerate(results["documents"][0]):
            metadata = results["metadatas"][0][i] if results["metadatas"] else {}
            distance = results["distances"][0][i] if results["distances"] else 0
            score = 1 - distance
            formatted.append({
                "chunk_id": results["ids"][0][i] if results["ids"] else f"chunk_{i}",
                "text": doc,
                "score": round(score, 4),
                "metadata": metadata,
            })
    return formatted


def get_corpus_stats() -> dict:
    collection = get_collection()
    total_chunks = collection.count()
    if total_chunks == 0:
        return {
            "total_documents": 0,
            "total_chunks": 0,
            "date_range": {"earliest": None, "latest": None},
            "geographies": [],
            "known_gaps": [],
        }

    all_data = collection.get(include=["metadatas"])
    metadatas = all_data["metadatas"] if all_data and all_data["metadatas"] else []

    docs = set()
    geographies = set()
    years = []
    for m in metadatas:
        if m:
            if "title" in m:
                docs.add(m["title"])
            if "geography" in m and m["geography"]:
                geographies.add(m["geography"])
            if "year" in m and m["year"]:
                years.append(int(m["year"]))

    date_range = {"earliest": None, "latest": None}
    if years:
        date_range["earliest"] = min(years)
        date_range["latest"] = max(years)

    return {
        "total_documents": len(docs),
        "total_chunks": total_chunks,
        "date_range": date_range,
        "geographies": sorted(geographies),
        "known_gaps": [],
    }


def get_all_sources() -> list[dict]:
    collection = get_collection()
    if collection.count() == 0:
        return []

    all_data = collection.get(include=["metadatas"])
    metadatas = all_data["metadatas"] if all_data and all_data["metadatas"] else []

    source_map = {}
    for m in metadatas:
        if not m:
            continue
        title = m.get("title", "Unknown")
        if title not in source_map:
            source_map[title] = {
                "title": title,
                "authors": m.get("authors", "Unknown"),
                "year": m.get("year", 0),
                "doi": m.get("doi"),
                "journal": m.get("journal"),
                "geography": m.get("geography"),
                "chunk_count": 0,
            }
        source_map[title]["chunk_count"] += 1

    return list(source_map.values())
