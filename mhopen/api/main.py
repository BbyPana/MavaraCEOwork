import os
from dotenv import load_dotenv

load_dotenv()

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from db.keys import init_db
from routes.query import router as query_router
from routes.keys import router as keys_router
from routes.corpus import router as corpus_router

app = FastAPI(
    title="MHOpen API",
    description="Menstrual Health Open Research API — query menstrual health research with plain language",
    version="0.1.0",
)

cors_origins = os.getenv("CORS_ORIGINS", "http://localhost:3000").split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(query_router, tags=["Query"])
app.include_router(keys_router, tags=["Keys"])
app.include_router(corpus_router, tags=["Corpus"])


@app.on_event("startup")
async def startup():
    init_db()


@app.get("/health")
async def health():
    return {"status": "ok", "service": "mhopen-api"}


@app.get("/")
async def root():
    return {
        "name": "MHOpen API",
        "version": "0.1.0",
        "docs": "/docs",
        "description": "Menstrual Health Open Research API",
    }
