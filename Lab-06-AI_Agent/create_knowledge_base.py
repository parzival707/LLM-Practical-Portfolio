
from pathlib import Path
import hashlib

from langchain_core.documents import Document
from langchain_ollama import OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_text_splitters import RecursiveCharacterTextSplitter

# 1. Project paths
BASE_DIR = Path(__file__).resolve().parent

KNOWLEDGE_FILE = BASE_DIR / "university_knowledge.txt"
DATABASE_DIR = BASE_DIR / "university_chroma_db"

# 2. Read university information
knowledge_text = KNOWLEDGE_FILE.read_text(
    encoding="utf-8"
)

print("University knowledge file loaded!")

# 3. Convert text into a document
documents = [
    Document(
        page_content=knowledge_text,
        metadata={"source": "university_knowledge.txt"}
    )
]

# 4. Split into smaller chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=350,
    chunk_overlap=40
)

chunks = text_splitter.split_documents(documents)

print("Total document chunks:", len(chunks))

# 5. Initialize Ollama embedding model
embeddings = OllamaEmbeddings(
    model="all-minilm"
)

# 6. Create persistent ChromaDB
vector_db = Chroma(
    collection_name="lab6_university",
    embedding_function=embeddings,
    persist_directory=str(DATABASE_DIR)
)

# 7. Add chunks using reproducible IDs
ids = [
    hashlib.sha256(
        f"{i}:{chunk.page_content}".encode("utf-8")
    ).hexdigest()
    for i, chunk in enumerate(chunks)
]

vector_db.add_documents(
    documents=chunks,
    ids=ids
)

print("Knowledge base created successfully!")

# 8. Test retrieval
results = vector_db.similarity_search(
    "How many library books can students borrow?",
    k=2
)

print("\nRetrieved information:")

for result in results:
    print(result.page_content)
    print("-" * 40)
