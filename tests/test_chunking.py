import unittest

from lifeadmin.chunking import chunk_pages
from lifeadmin.parser import ParsedPage


def page(number: int, text: str) -> ParsedPage:
    return ParsedPage(page_number=number, text=text)


class ChunkPagesTests(unittest.TestCase):
    def test_short_page_is_one_chunk_with_source(self) -> None:
        result = chunk_pages([page(3, "Rent is due monthly.")], "lease-a")
        self.assertEqual(len(result.chunks), 1)
        chunk = result.chunks[0]
        self.assertEqual(chunk.document_id, "lease-a")
        self.assertEqual(chunk.page_number, 3)
        self.assertEqual(chunk.chunk_index, 0)
        self.assertEqual(result.empty_pages, ())

    def test_chunks_never_span_pages(self) -> None:
        pages = [page(1, "Alpha " * 200), page(2, "Beta " * 200)]
        result = chunk_pages(pages, "lease-a", chunk_size=200, chunk_overlap=20)
        for chunk in result.chunks:
            self.assertFalse("Alpha" in chunk.text and "Beta" in chunk.text)

    def test_empty_and_whitespace_pages_are_reported(self) -> None:
        pages = [page(1, "Real text."), page(2, ""), page(3, "   \n  ")]
        result = chunk_pages(pages, "lease-a")
        self.assertEqual(result.empty_pages, (2, 3))
        self.assertEqual(len(result.chunks), 1)

    def test_long_page_splits_within_size_limit(self) -> None:
        result = chunk_pages(
            [page(1, "word " * 1000)], "lease-a", chunk_size=200, chunk_overlap=20
        )
        self.assertGreater(len(result.chunks), 1)
        for chunk in result.chunks:
            self.assertLessEqual(len(chunk.text), 220)

    def test_overlap_repeats_tail_in_next_chunk(self) -> None:
        text = " ".join(f"token{i}" for i in range(200))
        result = chunk_pages(
            [page(1, text)], "lease-a", chunk_size=200, chunk_overlap=40
        )
        first, second = result.chunks[0], result.chunks[1]
        self.assertIn(first.text[-20:], second.text)

    def test_invalid_settings_fail_fast(self) -> None:
        with self.assertRaises(ValueError):
            chunk_pages([page(1, "text")], "lease-a", chunk_size=0)
        with self.assertRaises(ValueError):
            chunk_pages([page(1, "text")], "lease-a", chunk_size=100, chunk_overlap=100)


if __name__ == "__main__":
    unittest.main()
