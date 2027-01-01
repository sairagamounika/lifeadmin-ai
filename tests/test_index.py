import tempfile
import unittest
from pathlib import Path

from lifeadmin.chunking import Chunk
from lifeadmin.index import ChunkIndex


class FakeEmbedder:
    """Deterministic stand-in so tests never download a model."""

    dimension = 3

    def embed(self, texts):
        vectors = []
        for text in texts:
            lowered = text.lower()
            if "rent" in lowered:
                vectors.append([1.0, 0.0, 0.0])
            elif "deposit" in lowered:
                vectors.append([0.0, 1.0, 0.0])
            else:
                vectors.append([0.0, 0.0, 1.0])
        return vectors


def chunk(index, page=1):
    return Chunk(
        document_id="doc",
        page_number=page,
        chunk_index=index,
        text=f"chunk {index}",
    )


class ChunkIndexTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.path = Path(self.tmp.name)
        self.index = ChunkIndex(self.path, FakeEmbedder())

    def tearDown(self):
        self.index.close()
        self.tmp.cleanup()

    def test_add_and_count(self):
        added = self.index.add_chunks([chunk(0), chunk(1, page=2)])
        self.assertEqual(added, 2)
        self.assertEqual(self.index.count(), 2)

    def test_reindexing_does_not_duplicate(self):
        self.index.add_chunks([chunk(0), chunk(1)])
        self.index.add_chunks([chunk(0), chunk(1)])
        self.assertEqual(self.index.count(), 2)

    def test_empty_input_stores_nothing(self):
        self.assertEqual(self.index.add_chunks([]), 0)
        self.assertEqual(self.index.count(), 0)

    def test_search_returns_closest_chunk_first(self):
        self.index.add_chunks(
            [
                Chunk("doc", 1, 0, "monthly rent is due"),
                Chunk("doc", 2, 1, "security deposit held"),
            ]
        )
        hits = self.index.search("rent question", top_k=1)
        self.assertEqual(hits[0].page_number, 1)
        self.assertAlmostEqual(hits[0].similarity, 1.0)

    def test_search_filters_by_document(self):
        self.index.add_chunks(
            [
                Chunk("doc-a", 1, 0, "rent terms"),
                Chunk("doc-b", 1, 0, "rent terms"),
            ]
        )
        hits = self.index.search("rent", top_k=4, document_id="doc-b")
        self.assertEqual([hit.document_id for hit in hits], ["doc-b"])

    def test_search_rejects_invalid_input(self):
        with self.assertRaises(ValueError):
            self.index.search("   ")
        with self.assertRaises(ValueError):
            self.index.search("rent", top_k=0)

    if __name__ == "__main__":
        unittest.main()
