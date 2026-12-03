"""Streamlit interface: upload multiple PDFs, rebuild the index, and ask questions."""
from pathlib import Path
import streamlit as st
from config import PDF_DIR, CHROMA_DIR, LLM_NAME, EMBEDDING_NAME
from ingest import build_index
from rag_pipeline import ask_documents

st.set_page_config(page_title="Lab 5 — University RAG Assistant", page_icon="📚")
st.title("📚 University Knowledge Assistant")
st.caption(f"Local RAG: Ollama {LLM_NAME} · Embeddings {EMBEDDING_NAME} · ChromaDB")
st.write("Upload PDF documents, build an index, then ask questions about their contents.")

files = st.file_uploader("Upload PDF files", type=["pdf"], accept_multiple_files=True)
if files and st.button("Save uploaded PDFs"):
    for uploaded in files:
        filename = Path(uploaded.name).name
        (PDF_DIR / filename).write_bytes(uploaded.getvalue())
    st.success(f"Saved {len(files)} PDF file(s). Click Rebuild document index.")

local_pdfs = sorted(PDF_DIR.glob("*.pdf"))
st.write(f"PDF files on this computer: **{len(local_pdfs)}**")
if local_pdfs:
    with st.expander("Show local PDF filenames"):
        for p in local_pdfs:
            st.write(f"- {p.name}")

if st.button("Rebuild document index", disabled=not local_pdfs):
    try:
        with st.spinner("Reading PDFs and embedding text with Ollama..."):
            count, pages, chunks = build_index()
        st.success(f"Indexed {count} PDFs / {pages} pages / {chunks} chunks.")
    except Exception as exc:
        st.error(f"Index failed: {exc}")

st.divider()
question = st.text_input("Ask a question about your uploaded PDFs")
if st.button("Ask", disabled=not question.strip()):
    if not CHROMA_DIR.exists():
        st.warning("Build the document index first.")
    else:
        try:
            with st.spinner("Searching and generating answer..."):
                answer, docs = ask_documents(question)
            st.subheader("Answer")
            st.write(answer)
            with st.expander("Retrieved evidence (sources)"):
                for doc in docs:
                    st.markdown(f"**{doc.metadata.get('source', '?')} — page {doc.metadata.get('page', '?')}**")
                    st.text(doc.page_content[:1200])
        except Exception as exc:
            st.error(f"RAG error: {exc}")
