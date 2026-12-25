"""PDF parsing with page-level provenance.

The parser returns raw extracted text per page. Cleaning and
normalisation are deliberately separate steps so extraction
artefacts stay visible and testable.
"""

from dataclasses import dataclass
from pathlib import Path

import pymupdf


@dataclass(frozen=True)
class ParsedPage:
    """One page of extracted text with its 1-based page number."""

    page_number: int
    text: str


def parse_pdf(path: Path) -> list[ParsedPage]:
    """Extract raw text from a PDF, preserving page numbers.

    Raises:
        FileNotFoundError: If the path does not exist.
        ValueError: If the file is not a PDF.
        pymupdf.FileDataError: If the PDF is corrupt or empty.
    """
    if not path.is_file():
        raise FileNotFoundError(f"No file at {path}")
    if path.suffix.lower() != ".pdf":
        raise ValueError(f"Expected a PDF, got {path.name}")

    pages: list[ParsedPage] = []
    with pymupdf.open(path) as document:
        for index, page in enumerate(document, start=1):
            pages.append(ParsedPage(page_number=index, text=page.get_text("text")))
    return pages
