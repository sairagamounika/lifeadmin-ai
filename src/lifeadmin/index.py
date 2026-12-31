"""Persistent vector index for document chunks."""

from collections.abc import Sequence
from pathlib import Path

import chromadb

from lifeadmin.chunking import Chunk
from lifeadmin.embeddings import Embedder

COLLECTION_NAME = "document_chunks"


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

    def close(self) -> None:
        self._client.close()
