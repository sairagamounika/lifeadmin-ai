"""Page-bounded text chunking with citations.

Chunks never span pages, so every chunk cites exactly one page.
Pages with no extractable text are reported, never silently dropped.
"""

from dataclasses import dataclass

from lifeadmin.parser import ParsedPage

_SEPARATORS = ("\n\n", "\n", ". ", " ", "")


@dataclass(frozen=True)
class Chunk:
    document_id: str
    page_number: int
    chunk_index: int
    text: str


@dataclass(frozen=True)
class ChunkingResult:
    chunks: tuple[Chunk, ...]
    empty_pages: tuple[int, ...]


def chunk_pages(
    pages: list[ParsedPage],
    document_id: str,
    chunk_size: int = 800,
    chunk_overlap: int = 120,
) -> ChunkingResult:
    if chunk_size <= 0:
        raise ValueError("chunk_size must be positive")
    if not 0 <= chunk_overlap < chunk_size:
        raise ValueError("chunk_overlap must be smaller than chunk_size")

    chunks: list[Chunk] = []
    empty_pages: list[int] = []
    for page in pages:
        text = page.text.strip()
        if not text:
            empty_pages.append(page.page_number)
            continue
        pieces = _split(text, chunk_size, _SEPARATORS)
        for piece in _merge(pieces, chunk_size, chunk_overlap):
            chunks.append(
                Chunk(
                    document_id=document_id,
                    page_number=page.page_number,
                    chunk_index=len(chunks),
                    text=piece,
                )
            )
    return ChunkingResult(chunks=tuple(chunks), empty_pages=tuple(empty_pages))


def _split(text: str, chunk_size: int, separators: tuple[str, ...]) -> list[str]:
    if len(text) <= chunk_size:
        return [text]
    separator = next((s for s in separators if s and s in text), "")
    if not separator:
        return [text[i : i + chunk_size] for i in range(0, len(text), chunk_size)]
    pieces: list[str] = []
    remaining = separators[separators.index(separator) + 1 :]
    for part in text.split(separator):
        part = part.strip()
        if part:
            pieces.extend(_split(part, chunk_size, remaining))
    return pieces


def _merge(pieces: list[str], chunk_size: int, chunk_overlap: int) -> list[str]:
    merged: list[str] = []
    current = ""
    for piece in pieces:
        candidate = f"{current} {piece}".strip() if current else piece
        if len(candidate) <= chunk_size:
            current = candidate
            continue
        if current:
            merged.append(current)
            tail = current[-chunk_overlap:] if chunk_overlap else ""
            current = f"{tail} {piece}".strip() if tail else piece
        else:
            current = piece
    if current:
        merged.append(current)
    return merged
