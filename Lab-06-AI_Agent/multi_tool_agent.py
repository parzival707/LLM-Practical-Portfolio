
from datetime import datetime
from pathlib import Path
import platform
import subprocess
import psutil

from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    ToolMessage
)


# Store test files inside our project
BASE_DIR = Path(__file__).resolve().parent
FILES_DIR = BASE_DIR / "test_files"
FILES_DIR.mkdir(exist_ok=True)


# TOOL 1 - Calculator
@tool
def calculate(a: float, b: float, operation: str) -> str:
    """Calculate two numbers. Operations: add, subtract, multiply, divide."""

    operations = {
        "add": a + b,
        "subtract": a - b,
        "multiply": a * b,
        "divide": a / b if b != 0 else "Cannot divide by zero"
    }

    return str(operations.get(operation, "Invalid operation"))


# TOOL 2 - Date and Time
@tool
def get_date_time() -> str:
    """Get the computer's current local date and time."""

    return datetime.now().strftime(
        "%d %B %Y, %I:%M %p"
    )


# TOOL 3 - Notepad
@tool
def open_notepad(text: str) -> str:
    """Open Windows Notepad containing the supplied text."""

    file_path = FILES_DIR / "notepad_demo.txt"

    file_path.write_text(text, encoding="utf-8")

    subprocess.Popen(["notepad.exe", str(file_path)])

    return f"Opened Notepad with text: {text}"


# TOOL 4 - File Search
@tool
def search_files(extension: str) -> str:
    """Find files of a given extension inside the test_files folder."""

    extension = extension.strip().lower().lstrip(".")

    if not extension.isalnum():
        return "Invalid file extension."

    matches = [
        str(path)
        for path in FILES_DIR.glob(f"*.{extension}")
        if path.is_file()
    ]

    if not matches:
        return f"No .{extension} files found."

    return "\n".join(matches[:20])


# TOOL 5 - File Creation
@tool
def create_text_file(filename: str, content: str) -> str:
    """Create a new text file inside the test_files folder."""

    if (
        Path(filename).name != filename
        or not filename.lower().endswith(".txt")
    ):
        return "Only simple .txt filenames are allowed."

    file_path = FILES_DIR / filename

    if file_path.exists():
        return f"File already exists: {file_path}"

    file_path.write_text(content, encoding="utf-8")

    return f"Created file: {file_path}"


# TOOL 6 - System Information
@tool
def get_system_info() -> str:
    """Get Windows operating system, CPU and RAM information."""

    memory_gb = psutil.virtual_memory().total / (1024 ** 3)

    return (
        f"Operating System: {platform.system()} "
        f"{platform.release()}\n"
        f"Processor: {platform.processor()}\n"
        f"CPU Cores (logical): {psutil.cpu_count()}\n"
        f"Total RAM: {memory_gb:.2f} GB"
    )


# REGISTER ALL TOOLS
tools = [
    calculate,
    get_date_time,
    open_notepad,
    search_files,
    create_text_file,
    get_system_info
]

tool_map = {t.name: t for t in tools}

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

ai = llm.bind_tools(tools)

messages = [
    SystemMessage(
        content=(
            "You are a helpful Windows AI assistant. "
            "Use the provided tools whenever a request "
            "requires calculation, date/time, Notepad, "
            "file operations or system information. "
            "Never claim an action succeeded unless "
            "a tool confirms it."
        )
    )
]

print("Multi-Tool AI Agent is ready!")
print("Type 'exit' to quit.")


# AGENT EXECUTION LOOP
while True:

    user_input = input("\nYou: ").strip()

    if user_input.lower() == "exit":
        break

    if not user_input:
        continue

    messages.append(HumanMessage(content=user_input))

    for _ in range(5):

        response = ai.invoke(messages)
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

            messages.append(
                ToolMessage(
                    content=str(result),
                    tool_call_id=call["id"]
                )
            )

    else:
        print("AI: Tool-call limit reached.")
