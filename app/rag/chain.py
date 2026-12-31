from langchain_core.documents import Document
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI

from app.config import settings
from app.rag.vectorstore import get_vectorstore

SYSTEM_PROMPT = (
    "You are a precise knowledge assistant. Answer the user's question using ONLY the "
    "provided context. If the answer is not contained in the context, say that you do not "
    "have enough information and suggest what is missing. Cite the sources you rely on by "
    "referring to them as [1], [2], and so on. Be concise, factual and structured."
)

PROMPT = ChatPromptTemplate.from_messages(
    [
        ("system", SYSTEM_PROMPT),
        ("human", "Context:\n{context}\n\nQuestion: {question}"),
    ]
)


def get_llm() -> ChatOpenAI:
    return ChatOpenAI(
        model=settings.llm_model,
        temperature=settings.temperature,
        base_url=settings.llm_base_url,
        api_key=settings.llm_api_key,
    )


def format_context(documents: list[Document]) -> str:
    blocks = []
    for index, document in enumerate(documents, start=1):
        source = document.metadata.get("source", "unknown")
        blocks.append(f"[{index}] {source}\n{document.page_content.strip()}")
    return "\n\n".join(blocks)


def to_sources(documents: list[Document]) -> list[dict]:
    return [
        {
            "source": document.metadata.get("source", "unknown"),
            "page": document.metadata.get("page"),
            "snippet": document.page_content.strip()[:280],
        }
        for document in documents
    ]


def answer(question: str, top_k: int | None = None) -> dict:
    k = top_k or settings.top_k
    documents = get_vectorstore().similarity_search(question, k=k)

    if not documents:
        return {
            "answer": "The knowledge base is empty. Please ingest documents first.",
            "sources": [],
        }

    messages = PROMPT.format_messages(
        context=format_context(documents),
        question=question,
    )
    response = get_llm().invoke(messages)

    return {"answer": response.content, "sources": to_sources(documents)}
