from functools import lru_cache

from langchain_chroma import Chroma

from app.config import settings


@lru_cache(maxsize=1)
def get_vectorstore() -> Chroma:
    return Chroma(
        collection_name=settings.collection_name,
        persist_directory=settings.chroma_dir,
    )


def count_chunks() -> int:
    try:
        return get_vectorstore()._collection.count()
    except Exception:
        return 0
