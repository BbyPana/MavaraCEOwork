from fastapi import APIRouter, Header, HTTPException
from typing import Optional
from models.query import QueryRequest, QueryResponse, QueryResult
from services.embedder import embed_query
from services.retriever import query_corpus
from services.llm import generate_summary, generate_plain_summary
from db.keys import validate_api_key

router = APIRouter()


@router.post("/query", response_model=QueryResponse)
async def query_research(
    request: QueryRequest,
    x_api_key: Optional[str] = Header(None),
):
    if not x_api_key:
        raise HTTPException(status_code=401, detail="X-API-Key header is required")
    if not validate_api_key(x_api_key):
        raise HTTPException(status_code=403, detail="Invalid or inactive API key")

    embedding = embed_query(request.question)
    results = query_corpus(embedding, top_k=request.top_k)

    summary = None
    if request.include_summary:
        try:
            if request.mode == "plain":
                summary = generate_plain_summary(request.question, results)
            else:
                summary = generate_summary(request.question, results)
        except Exception as e:
            summary = f"Summary generation unavailable: {str(e)}"

    return QueryResponse(
        question=request.question,
        results=[
            QueryResult(
                chunk_id=r["chunk_id"],
                text=r["text"],
                score=r["score"],
                metadata=r["metadata"],
            )
            for r in results
        ],
        summary=summary,
        total_results=len(results),
    )
