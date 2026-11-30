import streamlit as st
from paperpilot.pdf_loader import extract_pdf
from paperpilot.chunking import chunk_pages
from paperpilot.retrieval import HybridRetriever
from paperpilot.answering import build_grounded_answer

st.set_page_config(page_title='PaperPilot', page_icon='📚', layout='wide')
st.title('📚 PaperPilot — Research Intelligence')
st.caption('Evidence-first research PDF search with page-level citations.')
uploads = st.file_uploader('Upload research PDFs', type=['pdf'], accept_multiple_files=True)
semantic = st.toggle('Optional semantic retrieval (downloads a model on first use)', value=False)
if uploads:
 pages = []
    for upload in uploads:
 path = '/tmp/' + upload.name
        with open(path, 'wb') as handle:
 handle.write(upload.getvalue())
        try:
 pages.extend(extract_pdf(path))
        except Exception as exc:
 st.warning(f'{upload.name}: {exc}')
 chunks = chunk_pages(pages)
 st.success(f'Extracted {len(pages)} pages and indexed {len(chunks)} chunks.')
    if chunks:
 engine = HybridRetriever(chunks, use_semantic=semantic)
 question = st.text_input('Ask a question about your papers')
 count = st.slider('Evidence passages', 1, 10, 5)
        if st.button('Search papers', type='primary', disabled=not question.strip()):
 hits = engine.search(question, top_k=count)
 st.subheader('Grounded response')
 st.write(build_grounded_answer(question, hits))
 st.subheader('Retrieved passages')
            for rank, hit in enumerate(hits, start=1):
 chunk = hit['chunk']
                with st.expander(f'{rank}. {chunk.document} — page {chunk.page_number}'):
 st.write(chunk.text)
else:
 st.info('Upload one or more PDFs to begin. Files are processed in this session only.')
