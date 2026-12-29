"""Chunking check on a development lease."""

from pathlib import Path

from lifeadmin.chunking import chunk_pages
from lifeadmin.parser import parse_pdf

LEASE = Path("data/raw/sample-lease-pennsylvania.pdf")


def main() -> None:
    pages = parse_pdf(LEASE)
    result = chunk_pages(pages, document_id=LEASE.stem)
    lengths = [len(chunk.text) for chunk in result.chunks]
    print(f"{len(pages)} pages -> {len(result.chunks)} chunks")
    print(f"empty pages: {result.empty_pages}")
    print(
        f"chunk length min/avg/max: {min(lengths)}/{sum(lengths) // len(lengths)}/{max(lengths)}"
    )
    late = [c for c in result.chunks if "late" in c.text.lower()]
    print(
        f"chunks mentioning 'late': {len(late)} on pages {sorted({c.page_number for c in late})}"
    )
    print("--- first chunk ---")
    print(result.chunks[0].text[:300])


if __name__ == "__main__":
    main()
