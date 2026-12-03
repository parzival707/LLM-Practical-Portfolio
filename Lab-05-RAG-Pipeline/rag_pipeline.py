"""Search ChromaDB and ask local Llama 3.2 to answer using retrieved context."""
from langchain_chroma import Chroma
from langchain_ollama import OllamaEmbeddings, ChatOllama
from langchain_core.messages import SystemMessage, HumanMessage
from config import CHROMA_DIR, EMBEDDING_NAME, LLM_NAME, COLLECTION_NAME


def ask_documents(question: str, k: int = 4):
    if not question.strip():
        raise ValueError("Please enter a question.")
    if not CHROMA_DIR.exists():
        raise FileNotFoundError("No index yet. Add PDFs and run ingest.py first.")

    store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=OllamaEmbeddings(model=EMBEDDING_NAME),
        persist_directory=str(CHROMA_DIR),
    )
    docs = store.similarity_search(question, k=k)
    if not docs:
        return "No relevant document text found.", []

    context_parts = []
    for i, doc in enumerate(docs, 1):
        source = doc.metadata.get("source", "unknown")
        page = doc.metadata.get("page", "?")
        context_parts.append(f"[Source {i}: {source}, page {page}]\n{doc.page_content}")

    context = "\n\n".join(context_parts)
    llm = ChatOllama(model=LLM_NAME, temperature=0)
    result = llm.invoke([
        SystemMessage(content=(
            "You are a university document assistant. Answer ONLY from the supplied "
            "excerpts. If evidence is missing, say 'I could not find that in the "
            "uploaded documents.' Do not invent university rules, dates or facts. "
            "When possible, mention the source file and page number."
        )),
        HumanMessage(content=f"Document excerpts:\n{context}\n\nUser question: {question}"),
    ])
    return str(result.content).strip() or "The language model returned no text.", docs


if __name__ == "__main__":
    print("Local RAG assistant — type 'exit' to stop")
    while True:
        q = input("Question: ").strip()
        if q.lower() in ("exit", "quit"):
            break
        try:
            answer, docs = ask_documents(q)
            print("\nAnswer:", answer)
            for d in docs:
                print(f"  - {d.metadata.get('source', '?')} p.{d.metadata.get('page', '?')}")
        except Exception as exc:
            print("Error:", exc)
