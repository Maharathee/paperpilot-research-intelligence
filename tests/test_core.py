from paperpilot.pdf_loader import Page
from paperpilot.chunking import chunk_pages
from paperpilot.answering import build_grounded_answer
from paperpilot.evaluation import retrieval_metrics

def test_chunking_preserves_source_and_overlap():
 page = Page("sample.pdf", 3, "abcdefghij" * 12)
 chunks = chunk_pages([page], chunk_size=30, overlap=5)
    assert len(chunks) > 1
    assert all(item.document == "sample.pdf" and item.page_number == 3 for item in chunks)
    assert chunks[0].text[-5:] == chunks[1].text[:5]

def test_chunking_rejects_invalid_overlap():
    try:
        chunk_pages([], chunk_size=10, overlap=10)
        assert False, "Expected ValueError"
    except ValueError:
        pass

def test_answer_includes_page_citation():
 chunk = Page("paper.pdf", 4, "Evidence passage")
    class Item: pass
 item = Item(); item.document = chunk.document; item.page_number = chunk.page_number; item.text = chunk.text
 answer = build_grounded_answer("question", [{"chunk": item}])
    assert "[paper.pdf, page 4]" in answer

def test_retrieval_metrics():
 metrics = retrieval_metrics({"q": ["a", "b", "c"]}, {"q": {"b"}}, k=2)
    assert metrics["recall_at_k"] == 1.0
    assert metrics["mrr"] == 0.5
