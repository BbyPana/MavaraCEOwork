from pydantic import BaseModel
from typing import Optional


class CorpusStatsResponse(BaseModel):
    total_documents: int
    total_chunks: int
    date_range: dict
    geographies: list[str]
    known_gaps: list[str]
    corpus_version: str


class SourceDocument(BaseModel):
    title: str
    authors: str
    year: int
    doi: Optional[str] = None
    journal: Optional[str] = None
    geography: Optional[str] = None
    chunk_count: int


class CorpusSourcesResponse(BaseModel):
    sources: list[SourceDocument]
    total: int
