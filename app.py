import streamlit as st
from pathlib import Path
from tempfile import TemporaryDirectory
from paperpilot.pdf_loader import extract_pdf
from paperpilot.chunking import chunk_pages
from paperpilot.retrieval import HybridRetriever
from paperpilot.answering import build_grounded_answer

st.set_page_config(page_title="PaperPilot", page_icon="📚", layout="wide")
st.title("📚 PaperPilot — Research Intelligence")
st.caption("Evidence-first research PDF search with page-level citations.")

with st.sidebar:
    semantic = st.toggle("Optional semantic retrieval (downloads a model on first use)", value=False)
    top_k = st.slider("Evidence passages", 1, 10, 5)

question = st.text_input("Ask a question about your papers")
uploads = st.file_uploader("Upload research PDFs", type=["pdf"], accept_multiple_files=True)

if not uploads:
    st.info("Please upload at least one PDF to get started.")
else:
    extracted_pages = []
    page_counts = {}

    with TemporaryDirectory() as tmpdir:
        tmpdir_path = Path(tmpdir)
        for upload in uploads:
            file_path = tmpdir_path / upload.name
            try:
                with open(file_path, "wb") as f:
                    f.write(upload.getbuffer())
                pages = extract_pdf(str(file_path))
                extracted_pages.extend(pages)
                page_counts[upload.name] = len(pages)
            except Exception as exc:
                st.warning(f"{upload.name}: {exc}")

        if extracted_pages:
            chunks = chunk_pages(extracted_pages)
            st.success(f"Extracted {len(extracted_pages)} pages and indexed {len(chunks)} chunks.")

            if chunks:
                engine = HybridRetriever(chunks, use_semantic=semantic)

                if question.strip():
                    hits = engine.search(question, top_k=top_k)

                    st.subheader("Grounded response")
                    st.write(build_grounded_answer(question, hits))

                    st.subheader("Retrieved passages")
                    for rank, hit in enumerate(hits, start=1):
                        chunk = hit["chunk"]
                        with st.expander(f"{rank}. {chunk.document} — page {chunk.page_number}"):
                            st.write(chunk.text)
        else:
            st.warning("No pages were successfully extracted from the uploaded PDFs.")
