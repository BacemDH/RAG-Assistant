import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.rag.ingest import ingest


def main() -> None:
    result = ingest()
    print(f"Documents loaded: {result['documents']}")
    print(f"Chunks indexed:   {result['chunks']}")
    for source in result["sources"]:
        print(f"  - {source}")


if __name__ == "__main__":
    main()
