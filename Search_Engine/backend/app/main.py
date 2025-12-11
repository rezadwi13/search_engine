from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Any
import json
import os
import sys
from pathlib import Path

# Add backend directory to sys.path to allow imports from search module
sys.path.append(str(Path(__file__).parent.parent))

from search.preprocess import preprocess_text
from search.indexer import SearchEngine

app = FastAPI()

# Enable CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Inisialisasi search engine dengan data sample
current_dir = Path(__file__).parent.parent
DATA_PATH = current_dir / "data" / "sample_documents.json"
search_engine = SearchEngine(DATA_PATH)

class SearchQuery(BaseModel):
    query: str
    top_k: int = 10

@app.get("/")
async def root():
    return {"message": "Welcome to Simple Search Engine API"}

@app.post("/search")
async def search(query: SearchQuery):
    try:
        results = search_engine.search(query.query, top_k=query.top_k)
        return {"status": "success", "results": results}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
