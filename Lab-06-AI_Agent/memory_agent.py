
import sqlite3
from pathlib import Path

from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    ToolMessage
)

# DATABASE SETUP

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "agent_memory.db"


def initialize_database():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS memories (
                topic TEXT PRIMARY KEY,
                fact TEXT NOT NULL
            )
        """)


initialize_database()


# TOOL 1: SAVE MEMORY

@tool
def save_memory(topic: str, fact: str) -> str:
    """Save a user-provided fact for future conversations.
    Use a short topic such as name, course, or favorite_color.
    """

    topic = topic.strip().lower()
    fact = fact.strip()

    if not topic or not fact:
        return "Error: Topic and fact cannot be empty."

    with sqlite3.connect(DB_PATH) as conn:
        conn.execute(
            """
            INSERT INTO memories (topic, fact)
            VALUES (?, ?)
            ON CONFLICT(topic)
            DO UPDATE SET fact = excluded.fact
            """,
            (topic, fact)
        )

    return f"Memory saved under topic: {topic}"


# TOOL 2: SEARCH MEMORY

@tool
def search_memory(topic: str) -> str:
    """Retrieve a previously saved user fact from SQLite.
    Search using a short topic such as name or course.
    """

    topic = topic.strip().lower()

    with sqlite3.connect(DB_PATH) as conn:
        result = conn.execute(
            """
            SELECT fact
            FROM memories
            WHERE topic = ?
            """,
            (topic,)
        ).fetchone()

    if result:
        return result[0]

    return f"No saved memory found for: {topic}"


# TOOL 3: CALCULATOR

@tool
def calculate(a: float, b: float, operation: str) -> str:
    """Perform arithmetic on two numbers.
    Supports add, subtract, multiply, divide and symbols.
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

    symbol = operations.get(operation.strip().lower())

    if symbol == "+":
        return str(a + b)
    if symbol == "-":
        return str(a - b)
    if symbol == "*":
        return str(a * b)
    if symbol == "/":
        return str(a / b) if b != 0 else "Cannot divide by zero"

    return "Invalid operation"


# INITIALIZE AI

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

tools = [
    save_memory,
    search_memory,
    calculate
]

tool_map = {t.name: t for t in tools}

agent = llm.bind_tools(tools)

messages = [
    SystemMessage(
        content=(
            "You are a helpful AI assistant with SQLite memory. "
            "When the user explicitly asks you to remember a fact, "
            "always call save_memory. "
            "Use short, consistent topics, such as name or course. "
            "When asked to recall a saved fact, always call "
            "search_memory before answering. "
            "Do not invent memories or claim information was saved "
            "unless the tool confirms it. "
            "Use calculate for arithmetic."
        )
    )
]


# AGENT EXECUTION LOOP

print("AI Agent with SQLite Memory is ready!")
print("Type 'exit' to quit.")

while True:

    user_input = input("\nYou: ").strip()

    if user_input.lower() == "exit":
        break

    if not user_input:
        continue

    messages.append(HumanMessage(content=user_input))

    for _ in range(5):

        response = agent.invoke(messages)
        messages.append(response)

        if not response.tool_calls:
            print("\nAI:", response.content)
            break

        for call in response.tool_calls:

            tool_name = call["name"]

            print("Using tool:", tool_name)

            if tool_name in tool_map:
                try:
                    result = tool_map[tool_name].invoke(
                        call["args"]
                    )
                except Exception as error:
                    result = f"Tool error: {error}"
            else:
                result = "Unknown tool requested."

            print("Tool result:", result)

            messages.append(
                ToolMessage(
                    content=str(result),
                    tool_call_id=call["id"]
                )
            )

    else:
        print("AI: Tool-call limit reached.")
