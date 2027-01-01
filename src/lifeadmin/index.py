"""Persistent vector index for document chunks."""

from collections.abc import Sequence
from dataclasses import dataclass
from pathlib import Path

import chromadb

from lifeadmin.chunking import Chunk
from lifeadmin.embeddings import Embedder

COLLECTION_NAME = "document_chunks"


@dataclass(frozen=True)
class RetrievedChunk:
    """One search result with its source and similarity score."""

    text: str
    document_id: str
    page_number: int
    chunk_index: int
    similarity: float


class ChunkIndex:
    """Stores chunk vectors with source metadata for citation."""

    def __init__(self, path: Path, embedder: Embedder) -> None:
        self._embedder = embedder
        self._client = chromadb.PersistentClient(path=str(path))
        self._collection = self._client.get_or_create_collection(
            name=COLLECTION_NAME,
            metadata={"hnsw:space": "cosine"},
            embedding_function=None,
        )

    def add_chunks(self, chunks: Sequence[Chunk]) -> int:
        if not chunks:
            return 0
        vectors = self._embedder.embed([chunk.text for chunk in chunks])
        self._collection.upsert(
            ids=[f"{chunk.document_id}:{chunk.chunk_index}" for chunk in chunks],
            embeddings=vectors,
            documents=[chunk.text for chunk in chunks],
            metadatas=[
                {
                    "document_id": chunk.document_id,
                    "page_number": chunk.page_number,
                    "chunk_index": chunk.chunk_index,
                }
                for chunk in chunks
            ],
        )
        return len(chunks)

    def count(self) -> int:
        return self._collection.count()

    def search(
        self,
        question: str,
        top_k: int = 4,
        document_id: str | None = None,
    ) -> list[RetrievedChunk]:
        if not question.strip():
            raise ValueError("question must not be empty")
        if top_k <= 0:
            raise ValueError("top_k must be positive")
        vector = self._embedder.embed([question])[0]
        result = self._collection.query(
            query_embeddings=[vector],
            n_results=top_k,
            where={"document_id": document_id} if document_id else None,
        )
        return [
            RetrievedChunk(
                text=text,
                document_id=metadata["document_id"],
                page_number=metadata["page_number"],
                chunk_index=metadata["chunk_index"],
                similarity=1.0 - distance,
            )
            for text, metadata, distance in zip(
                result["documents"][0],
                result["metadatas"][0],
                result["distances"][0],
                strict=True,
            )
        ]

    def close(self) -> None:
        self._client.close()
