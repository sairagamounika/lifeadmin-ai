"""Run reference questions against the Pennsylvania sample lease."""

from pathlib import Path

from lifeadmin.chunking import chunk_pages
from lifeadmin.embeddings import Embedder
from lifeadmin.index import ChunkIndex
from lifeadmin.parser import parse_pdf

LEASE = Path("data/raw/sample-lease-pennsylvania.pdf")
QUESTIONS = [
    "How much is the monthly rent?",
    "How much is the security deposit?",
    "What happens if rent is paid late?",
    "Are pets allowed and what do they cost?",
]


def main() -> None:
    pages = parse_pdf(LEASE)
    result = chunk_pages(pages, document_id=LEASE.stem)
    index = ChunkIndex(Path("chroma_db"), Embedder())
    index.add_chunks(result.chunks)
    for question in QUESTIONS:
        print(f"\nQ: {question}")
        for hit in index.search(question, top_k=4, document_id=LEASE.stem):
            snippet = " ".join(hit.text.split())[:160]
            print(f"  p.{hit.page_number} sim={hit.similarity:.3f} {snippet}")
    index.close()


if __name__ == "__main__":
    main()
