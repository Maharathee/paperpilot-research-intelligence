# PaperPilot — Research Intelligence AI

A local-first research assistant prototype for asking questions across research PDFs. PaperPilot extracts page-level text, chunks passages, retrieves evidence with TF-IDF lexical search plus optional Sentence-Transformers dense retrieval, fuses rankings using Reciprocal Rank Fusion (RRF), and returns evidence excerpts with page citations.

## Features
- Multi-PDF upload and page-aware text extraction.
- Overlap-aware chunking that preserves document and page metadata.
- Lexical TF-IDF retrieval and optional dense embeddings.
- Reciprocal Rank Fusion to combine ranked result lists.
- Evidence-first answers with explicit source/page citations.
- Evaluation helpers for Recall@k and mean reciprocal rank.

## Run locally
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
streamlit run app.py
```

Upload one or more PDFs in the browser, enter a question, and inspect the retrieved passages and page citations.

## Optional semantic retrieval
Install `sentence-transformers` and `torch`, then enable the semantic retrieval toggle. The first run downloads `all-MiniLM-L6-v2`. If model loading fails, the retriever falls back to lexical search.

## Project structure
- `app.py`: Streamlit interface
- `paperpilot/pdf_loader.py`: PDF extraction
- `paperpilot/chunking.py`: chunking and metadata
- `paperpilot/retrieval.py`: hybrid retrieval and RRF
- `paperpilot/answering.py`: evidence formatting
- `paperpilot/evaluation.py`: retrieval metrics
- `tests/test_core.py`: unit tests

## Research integrity and limitations
The default answerer is deliberately extractive: it displays retrieved evidence and does not claim to generate a verified synthesis. Scanned PDFs need OCR (not included); complex tables may extract imperfectly. Semantic retrieval is optional. Validate every cited page before using evidence in academic work. Uploaded PDFs are processed in the current app session and are not persisted by the app.

## Roadmap
OCR, multilingual embeddings, cross-encoder reranking, persistent vector storage, citation-aware LLM generation behind a verifiable interface, and benchmark datasets.

## License
MIT
