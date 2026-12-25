"""Tests for the PDF parser's page provenance and failure modes."""

import tempfile
import unittest
from pathlib import Path

import pymupdf

from lifeadmin.parser import parse_pdf


def make_pdf(path: Path, page_texts: list[str]) -> None:
    """Write a minimal synthetic PDF fixture for unit tests."""
    document = pymupdf.open()
    for text in page_texts:
        page = document.new_page()
        page.insert_text((72, 72), text)
    document.save(path)
    document.close()


class ParsePdfTests(unittest.TestCase):
    def test_pages_are_one_based_and_in_order(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "fixture.pdf"
            make_pdf(path, ["First page", "Second page"])
            pages = parse_pdf(path)
        self.assertEqual([p.page_number for p in pages], [1, 2])
        self.assertIn("First page", pages[0].text)
        self.assertIn("Second page", pages[1].text)

    def test_missing_file_fails_fast(self) -> None:
        with self.assertRaises(FileNotFoundError):
            parse_pdf(Path("data/raw/does-not-exist.pdf"))

    def test_non_pdf_fails_fast(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "notes.txt"
            path.write_text("not a pdf", encoding="utf-8")
            with self.assertRaises(ValueError):
                parse_pdf(path)

    def test_corrupt_pdf_raises_file_data_error(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "corrupt.pdf"
            path.write_bytes(b"this is not pdf content")
            with self.assertRaises(pymupdf.FileDataError):
                parse_pdf(path)


if __name__ == "__main__":
    unittest.main()
