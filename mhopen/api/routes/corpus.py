from fastapi import APIRouter, Header, HTTPException
from typing import Optional
from models.corpus import CorpusStatsResponse, CorpusSourcesResponse, SourceDocument
from services.retriever import get_corpus_stats, get_all_sources
from db.keys import validate_api_key
import os

router = APIRouter()


@router.get("/corpus/stats", response_model=CorpusStatsResponse)
async def corpus_stats(x_api_key: Optional[str] = Header(None)):
    if not x_api_key:
        raise HTTPException(status_code=401, detail="X-API-Key header is required")
    if not validate_api_key(x_api_key):
        raise HTTPException(status_code=403, detail="Invalid or inactive API key")

    stats = get_corpus_stats()
    return CorpusStatsResponse(
        total_documents=stats["total_documents"],
        total_chunks=stats["total_chunks"],
        date_range=stats["date_range"],
        geographies=stats["geographies"],
        known_gaps=stats["known_gaps"],
        corpus_version=os.getenv("CORPUS_VERSION", "v0.1"),
    )


@router.get("/corpus/sources", response_model=CorpusSourcesResponse)
async def corpus_sources(x_api_key: Optional[str] = Header(None)):
    if not x_api_key:
        raise HTTPException(status_code=401, detail="X-API-Key header is required")
    if not validate_api_key(x_api_key):
        raise HTTPException(status_code=403, detail="Invalid or inactive API key")

    sources = get_all_sources()
    return CorpusSourcesResponse(
        sources=[SourceDocument(**s) for s in sources],
        total=len(sources),
    )
