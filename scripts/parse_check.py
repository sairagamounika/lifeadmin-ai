"""Manual check: parse the sample leases and report page structure."""

from pathlib import Path

from lifeadmin.parser import parse_pdf

SAMPLES = [
    Path("data/raw/sample-lease-pennsylvania.pdf"),
    Path("data/raw/sample-lease-florida.pdf"),
]


def main() -> None:
    for path in SAMPLES:
        pages = parse_pdf(path)
        total_chars = sum(len(page.text) for page in pages)
        print(f"{path.name}: {len(pages)} pages, {total_chars} characters")
        print(f"--- page {pages[0].page_number} excerpt ---")
        print(pages[0].text[:600])
        print()


if __name__ == "__main__":
    main()
