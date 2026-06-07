from pydantic import BaseModel, EmailStr
from typing import Optional


class QueryRequest(BaseModel):
    question: str
    top_k: int = 5
    mode: str = "research"
    include_summary: bool = False


class QueryResult(BaseModel):
    chunk_id: str
    text: str
    score: float
    metadata: dict


class QueryResponse(BaseModel):
    question: str
    results: list[QueryResult]
    summary: Optional[str] = None
    total_results: int


class RegisterRequest(BaseModel):
    email: str
    name: str
    affiliation: str
    intended_use: str


class RegisterResponse(BaseModel):
    api_key: str
    email: str
    name: str
    message: str
