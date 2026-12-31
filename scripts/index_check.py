"""Index the Pennsylvania sample lease and report stored chunk count."""

from pathlib import Path

from lifeadmin.chunking import chunk_pages
from lifeadmin.embeddings import Embedder
from lifeadmin.index import ChunkIndex
from lifeadmin.parser import parse_pdf

LEASE = Path("data/raw/sample-lease-pennsylvania.pdf")
INDEX_PATH = Path("chroma_db")


def main() -> None:
    pages = parse_pdf(LEASE)
    result = chunk_pages(pages, document_id=LEASE.stem)
    embedder = Embedder()
    index = ChunkIndex(INDEX_PATH, embedder)
    added = index.add_chunks(result.chunks)
    print(f"pages: {len(pages)}")
    print(f"chunks indexed: {added}")
    print(f"embedding dimension: {embedder.dimension}")
    print(f"total stored: {index.count()}")


if __name__ == "__main__":
    main()
