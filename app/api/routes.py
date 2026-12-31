from fastapi import APIRouter, HTTPException

from app.api.schemas import IngestResponse, QueryRequest, QueryResponse, StatsResponse
from app.rag.chain import answer
from app.rag.ingest import ingest
from app.rag.vectorstore import count_chunks

router = APIRouter()


@router.get("/health")
def health() -> dict:
    return {"status": "ok"}


@router.get("/stats", response_model=StatsResponse)
def stats() -> StatsResponse:
    return StatsResponse(chunks=count_chunks())


@router.post("/ingest", response_model=IngestResponse)
def run_ingest() -> IngestResponse:
    try:
        result = ingest()
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
    return IngestResponse(**result)


@router.post("/query", response_model=QueryResponse)
def query(payload: QueryRequest) -> QueryResponse:
    try:
        result = answer(payload.question, payload.top_k)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
    return QueryResponse(**result)
