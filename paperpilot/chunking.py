from dataclasses import dataclass
from .pdf_loader import Page

@dataclass
class Chunk:
    chunk_id: str
    document: str
    page_number: int
    text: str

def chunk_pages(pages: list[Page], chunk_size: int = 900, overlap: int = 150) -> list[Chunk]:
    """Split page text into overlapping chunks while retaining source metadata."""
    if chunk_size &lt; 1 or overlap &lt; 0 or overlap &gt;= chunk_size:
        raise ValueError('Require chunk_size &gt; overlap &gt;= 0')
 chunks = []
    for page in pages:
 text = ' '.join(page.text.split())
 start = 0
        while start &lt; len(text):
 end = min(start + chunk_size, len(text))
 part = text[start:end].strip()
            if part:
 chunks.append(Chunk(f'{page.document}:p{page.page_number}:c{len(chunks)+1}', page.document, page.page_number, part))
            if end == len(text):
                break
            start = end - overlap
    return chunks
