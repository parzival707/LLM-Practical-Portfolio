
import sqlite3
from pathlib import Path

from langchain_ollama import ChatOllama, OllamaEmbeddings
from langchain_chroma import Chroma
from langchain_core.tools import tool
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    ToolMessage
)

# -----------------------------------
# 1. PROJECT PATHS
# -----------------------------------

BASE_DIR = Path(__file__).resolve().parent

DB_PATH = BASE_DIR / "agent_memory.db"
CHROMA_DIR = BASE_DIR / "university_chroma_db"

if not CHROMA_DIR.exists():
    raise FileNotFoundError(
        "ChromaDB not found. Run create_knowledge_base.py first."
    )

if not DB_PATH.exists():
    raise FileNotFoundError(
        "SQLite memory not found. Run memory_agent.py first."
    )

# -----------------------------------
# 2. CONNECT TO CHROMADB
# -----------------------------------

embeddings = OllamaEmbeddings(
    model="all-minilm"
)

vector_db = Chroma(
    collection_name="lab6_university",
    embedding_function=embeddings,
    persist_directory=str(CHROMA_DIR)
)

# -----------------------------------
# 3. CALCULATOR TOOL
# -----------------------------------

@tool
def calculate(a: float, b: float, operation: str) -> str:
    """Perform arithmetic using add, subtract,
    multiply, divide, or +, -, *, /.
    """

    operations = {
        "add": "+",
        "+": "+",
        "subtract": "-",
        "-": "-",
        "multiply": "*",
        "*": "*",
        "divide": "/",
        "/": "/"
    }

    symbol = operations.get(
        operation.strip().lower()
    )

    if symbol == "+":
        return str(a + b)

    if symbol == "-":
        return str(a - b)

    if symbol == "*":
        return str(a * b)

    if symbol == "/":
        if b == 0:
            return "Cannot divide by zero."
        return str(a / b)

    return "Invalid operation."


# -----------------------------------
# 4. SQLITE MEMORY SEARCH TOOL
# -----------------------------------

@tool
def search_memory(topic: str) -> str:
    """Search previously saved user information
    in the SQLite memory database.
    """

    topic = topic.strip().lower()

    with sqlite3.connect(DB_PATH) as conn:
        result = conn.execute(
            "SELECT fact FROM memories WHERE topic = ?",
            (topic,)
        ).fetchone()

    if result:
        return result[0]

    return "No saved memory found for that topic."


# -----------------------------------
# 5. RAG SEARCH TOOL
# -----------------------------------

@tool
def rag_search(query: str) -> str:
    """Search the university knowledge base for
    relevant information about university services,
    library rules, offices and IT support.
    """

    documents = vector_db.similarity_search(
        query,
        k=3
    )

    if not documents:
        return "No relevant university information found."

    results = []

    for i, document in enumerate(documents, start=1):
        source = document.metadata.get(
            "source", "Unknown source"
        )

        results.append(
            f"Source {i}: {source}\n"
            f"{document.page_content}"
        )

    return "\n\n".join(results)


# -----------------------------------
# 6. INITIALIZE LLAMA 3.2
# -----------------------------------

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

tools = [
    calculate,
    search_memory,
    rag_search
]

tool_map = {
    t.name: t for t in tools
}

agent = llm.bind_tools(tools)

# -----------------------------------
# 7. AGENT INSTRUCTIONS
# -----------------------------------

messages = [
    SystemMessage(
        content=(
            "You are a university AI assistant. "
            "Use calculate for mathematical questions. "
            "Use search_memory for questions about saved user facts. "
            "Use rag_search for questions about university information. "
            "Answer university questions only using retrieved evidence. "
            "If the retrieved evidence does not contain the answer, "
            "say that the information is not available. "
            "The university knowledge base contains fictional demo data. "
            "Do not present it as real university policy. "
            "Never claim you used a tool unless it was actually called."
        )
    )
]

# -----------------------------------
# 8. AGENT EXECUTION LOOP
# -----------------------------------

print("RAG-Powered AI Agent is ready!")
print("Available tools: Calculator, SQLite Memory, RAG Search")
print("Type 'exit' to quit.")

while True:

    user_input = input("\nYou: ").strip()

    if user_input.lower() == "exit":
        break

    if not user_input:
        continue

    messages.append(
        HumanMessage(content=user_input)
    )

    for _ in range(5):

        response = agent.invoke(messages)

        messages.append(response)

        if not response.tool_calls:
            print("\nAI:", response.content)
            break

        for call in response.tool_calls:

            tool_name = call["name"]

            print("\nUsing tool:", tool_name)

            if tool_name in tool_map:
                try:
                    result = tool_map[tool_name].invoke(
                        call["args"]
                    )
                except Exception as error:
                    result = f"Tool error: {error}"
            else:
                result = "Unknown tool requested."

            print("Tool Result:", result)

            messages.append(
                ToolMessage(
                    content=str(result),
                    tool_call_id=call["id"]
                )
            )

    else:
        print("AI: Maximum tool calls reached.")
