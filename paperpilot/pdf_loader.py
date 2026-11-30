from dataclasses import dataclass
from pathlib import Path
from pypdf import PdfReader

@dataclass
class Page:
    document: str
    page_number: int
    text: str

def extract_pdf(path: str | Path) -> list[Page]:
    """Extract non-empty text pages from a PDF, preserving page numbers."""
    source = Path(path)
    reader = PdfReader(str(source))
    pages = []
    for number, page in enumerate(reader.pages, start=1):
        text = (page.extract_text() or '').strip()
        if text:
            pages.append(Page(source.name, number, text))
    return pages
