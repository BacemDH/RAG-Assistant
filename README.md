# RAG Knowledge Assistant

A production-style **Retrieval-Augmented Generation** service that answers questions over
your own documents and cites the sources it used.

Built with **FastAPI**, **LangChain** and **ChromaDB**. Embeddings run **fully locally**
(ONNX `all-MiniLM-L6-v2`, no API key), and the chat model is any **OpenAI-compatible
endpoint** — for example a local [FreeLLMAPI](https://github.com/tashfeenahmed/freellmapi)
server, Ollama or LM Studio. Ships with a REST API, a small web chat UI, Docker support,
tests and CI.

## Architecture

```
                ┌────────────┐      ┌──────────────────┐      ┌────────────┐
  documents ──▶ │  Ingest    │ ───▶ │  Chunking +      │ ───▶ │  ChromaDB  │
  (.md/.txt/    │  loaders   │      │  local ONNX      │      │  vector    │
   .pdf)        └────────────┘      │  embeddings      │      │  store     │
                                    └──────────────────┘      └─────┬──────┘
                                                                     │ top-k
  question ────────────────────────────────────────────────────────┐ │
                                                                    ▼ ▼
                              ┌───────────────┐   grounded prompt  ┌────────────────┐
                              │  FastAPI      │ ─────────────────▶ │  OpenAI-compat │
                              │  /api/query   │ ◀───────────────── │  LLM endpoint  │
                              └───────────────┘   answer + sources └────────────────┘
```

Pipeline:

1. **Ingestion** — loads `.md`, `.txt` and `.pdf` files, splits them into overlapping chunks
   and stores their local embeddings in ChromaDB.
2. **Retrieval** — embeds the question locally and fetches the top-k most relevant chunks.
3. **Generation** — sends the retrieved chunks as context to the chat model, which must
   answer only from that context and cite sources.

Embeddings never leave the machine. Only the final prompt goes to the configured
OpenAI-compatible endpoint.

## Features

- Local embeddings (no embedding API key required)
- Provider-agnostic chat via any OpenAI-compatible `base_url` (FreeLLMAPI, Ollama, LM Studio, OpenAI...)
- Multi-format ingestion (Markdown, plain text, PDF)
- Configurable chunking, top-k and temperature via environment variables
- Grounded answers with source citations (no hallucinated facts)
- REST API with auto-generated Swagger docs
- Lightweight web chat UI served at `/`
- Dockerfile and docker-compose for one-command deployment
- Unit tests and GitHub Actions CI

## Project structure

```
rag-knowledge-assistant/
├── app/
│   ├── main.py              # FastAPI app + static UI
│   ├── config.py            # settings from environment
│   ├── api/
│   │   ├── routes.py        # /api endpoints
│   │   └── schemas.py       # Pydantic models
│   └── rag/
│       ├── vectorstore.py   # ChromaDB wrapper (local embeddings)
│       ├── ingest.py        # load, split and index documents
│       └── chain.py         # retrieval + prompt + LLM
├── static/index.html        # web chat UI
├── data/                    # knowledge base (sample docs included)
├── scripts/ingest.py        # CLI ingestion
├── tests/                   # pytest suite
├── Dockerfile
└── docker-compose.yml
```

## Getting started

### 1. Install

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows
# source .venv/bin/activate    # macOS / Linux
pip install -r requirements.txt
```

### 2. Configure

```bash
copy .env.example .env         # Windows
# cp .env.example .env         # macOS / Linux
```

Point the app at your OpenAI-compatible endpoint:

```env
LLM_BASE_URL=http://127.0.0.1:31415/v1   # FreeLLMAPI desktop app
LLM_API_KEY=freellmapi-xxxxxxxxxxxxxxxx
LLM_MODEL=auto
```

Common endpoints:

| Provider            | `LLM_BASE_URL`                  | `LLM_MODEL` example |
|---------------------|---------------------------------|---------------------|
| FreeLLMAPI (app)    | `http://127.0.0.1:31415/v1`     | `auto`              |
| FreeLLMAPI (server) | `http://localhost:3001/v1`      | `auto`              |
| Ollama              | `http://localhost:11434/v1`     | `llama3.2`          |
| LM Studio           | `http://localhost:1234/v1`      | your loaded model   |
| OpenAI              | `https://api.openai.com/v1`     | `gpt-4o-mini`       |

### 3. Ingest the documents

Put your own files in `data/`, then run:

```bash
python scripts/ingest.py
```

The first run downloads the ~80 MB ONNX embedding model once; after that it is fully offline.

### 4. Run

```bash
uvicorn app.main:app --reload
```

Open http://localhost:8000 for the chat UI or http://localhost:8000/docs for the API docs.

## API

| Method | Endpoint      | Description                          |
|--------|---------------|--------------------------------------|
| GET    | `/api/health` | Health check                         |
| GET    | `/api/stats`  | Number of indexed chunks             |
| POST   | `/api/ingest` | Re-index the `data/` folder          |
| POST   | `/api/query`  | Ask a question, returns answer + sources |

Example:

```bash
curl -X POST http://localhost:8000/api/query \
  -H "Content-Type: application/json" \
  -d '{"question": "What is the maximum signed URL expiry?"}'
```

```json
{
  "answer": "The maximum expiry for a signed URL is 604800 seconds (7 days) [1].",
  "sources": [
    { "source": "api-reference.md", "page": null, "snippet": "expires_in is in seconds and must not exceed 604800 (7 days)." }
  ]
}
```

## Docker

```bash
docker compose up --build
```

## Tests

```bash
pytest -q
```

## Configuration reference

| Variable         | Default                       | Description                            |
|------------------|-------------------------------|----------------------------------------|
| `LLM_BASE_URL`   | `http://127.0.0.1:31415/v1`   | OpenAI-compatible endpoint              |
| `LLM_API_KEY`    | —                             | API key for that endpoint               |
| `LLM_MODEL`      | `auto`                        | Model name sent to the endpoint         |
| `CHROMA_DIR`     | `storage/chroma`              | Vector store persistence path           |
| `COLLECTION_NAME`| `knowledge_base`              | Chroma collection name                  |
| `DATA_DIR`       | `data`                        | Documents folder                        |
| `CHUNK_SIZE`     | `800`                         | Chunk size in characters                |
| `CHUNK_OVERLAP`  | `120`                         | Overlap between chunks                  |
| `TOP_K`          | `4`                           | Chunks retrieved per query              |
| `TEMPERATURE`    | `0.0`                         | LLM temperature                         |

## License

MIT
