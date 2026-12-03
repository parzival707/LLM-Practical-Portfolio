"""Read multiple local PDF files, split into chunks, and build ChromaDB."""
import shutil
from langchain_community.document_loaders import PyMuPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
from config import PDF_DIR, CHROMA_DIR, EMBEDDING_NAME, COLLECTION_NAME


def build_index():
    pdf_files = sorted(PDF_DIR.glob("*.pdf"))
    if not pdf_files:
        raise FileNotFoundError(f"No PDFs found in {PDF_DIR}. Add PDFs before indexing.")

    pages = []
    for pdf_path in pdf_files:
        loaded = PyMuPDFLoader(str(pdf_path)).load()
        for doc in loaded:
            doc.metadata["source"] = pdf_path.name
            doc.metadata["page"] = int(doc.metadata.get("page", 0)) + 1
            if doc.page_content.strip():
                pages.append(doc)

    if not pages:
        raise ValueError("No selectable text found. Scanned/image-only PDFs may require OCR.")

    splitter = RecursiveCharacterTextSplitter(chunk_size=800, chunk_overlap=120)
    chunks = splitter.split_documents(pages)
    if not chunks:
        raise ValueError("The PDFs did not produce any searchable text chunks.")

    # This is a rebuild: only the local, generated Chroma index is deleted.
    if CHROMA_DIR.exists():
        shutil.rmtree(CHROMA_DIR)

    embeddings = OllamaEmbeddings(model=EMBEDDING_NAME)
    Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        collection_name=COLLECTION_NAME,
        persist_directory=str(CHROMA_DIR),
    )
    return len(pdf_files), len(pages), len(chunks)


if __name__ == "__main__":
    files, pages, chunks = build_index()
    print(f"Index complete: {files} PDFs, {pages} text pages, {chunks} chunks")
    print(f"Index saved under: {CHROMA_DIR}")
