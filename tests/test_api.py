from fastapi.testclient import TestClient
from langchain_core.documents import Document

from app.main import app
from app.rag.chain import format_context, to_sources

client = TestClient(app)


def test_health_endpoint():
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_index_page_served():
    response = client.get("/")
    assert response.status_code == 200
    assert "RAG Assistant" in response.text


def test_query_validation_rejects_empty_question():
    response = client.post("/api/query", json={"question": ""})
    assert response.status_code == 422


def test_format_context_numbers_sources():
    documents = [
        Document(page_content="first", metadata={"source": "a.md"}),
        Document(page_content="second", metadata={"source": "b.md"}),
    ]
    context = format_context(documents)
    assert "[1] a.md" in context
    assert "[2] b.md" in context


def test_to_sources_truncates_snippet():
    documents = [Document(page_content="x" * 500, metadata={"source": "a.md"})]
    sources = to_sources(documents)
    assert sources[0]["source"] == "a.md"
    assert len(sources[0]["snippet"]) == 280
