from pydantic import BaseModel, Field


class QueryRequest(BaseModel):
    question: str = Field(..., min_length=1, description="User question to answer.")
    top_k: int | None = Field(default=None, ge=1, le=10, description="Number of chunks to retrieve.")


class Source(BaseModel):
    source: str
    page: int | None = None
    snippet: str


class QueryResponse(BaseModel):
    answer: str
    sources: list[Source]


class IngestResponse(BaseModel):
    documents: int
    chunks: int
    sources: list[str]


class StatsResponse(BaseModel):
    chunks: int
