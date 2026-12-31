import tempfile
import unittest
from pathlib import Path

from lifeadmin.chunking import Chunk
from lifeadmin.index import ChunkIndex


class FakeEmbedder:
    """Deterministic stand-in so tests never download a model."""

    dimension = 3

    def embed(self, texts):
        return [[1.0, 0.0, 0.0] for _ in texts]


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


if __name__ == "__main__":
    unittest.main()
