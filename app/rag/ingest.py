from pathlib import Path

from langchain_core.documents import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pypdf import PdfReader

from app.config import settings
from app.rag.vectorstore import get_vectorstore

SUPPORTED_SUFFIXES = {".txt", ".md", ".pdf"}


def load_text(path: Path) -> list[Document]:
    content = path.read_text(encoding="utf-8", errors="ignore")
    return [Document(page_content=content, metadata={"source": path.name})]


def load_pdf(path: Path) -> list[Document]:
    reader = PdfReader(str(path))
    documents = []
    for page_number, page in enumerate(reader.pages):
        text = page.extract_text() or ""
        documents.append(
            Document(
                page_content=text,
                metadata={"source": path.name, "page": page_number},
            )
        )
    return documents


def load_documents(data_dir: str | Path) -> list[Document]:
    root = Path(data_dir)
    documents: list[Document] = []

    for path in sorted(root.rglob("*")):
        if not path.is_file() or path.suffix.lower() not in SUPPORTED_SUFFIXES:
            continue
        if path.suffix.lower() == ".pdf":
            documents.extend(load_pdf(path))
        else:
            documents.extend(load_text(path))

    return documents


def split_documents(documents: list[Document]) -> list[Document]:
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=settings.chunk_size,
        chunk_overlap=settings.chunk_overlap,
        add_start_index=True,
    )
    return splitter.split_documents(documents)


def ingest(data_dir: str | Path | None = None) -> dict:
    root = data_dir or settings.data_dir
    documents = load_documents(root)

    if not documents:
        return {"documents": 0, "chunks": 0, "sources": []}

    chunks = split_documents(documents)
    store = get_vectorstore()
    store.reset_collection()
    store.add_documents(chunks)

    sources = sorted({document.metadata.get("source", "unknown") for document in documents})
    return {"documents": len(documents), "chunks": len(chunks), "sources": sources}
