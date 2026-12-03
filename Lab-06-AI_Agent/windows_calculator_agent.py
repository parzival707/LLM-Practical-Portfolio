
import subprocess
import time

import pyautogui
import pygetwindow as gw

from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    ToolMessage
)


# Tool 1: Open Windows Calculator and perform calculations
@tool
def windows_calculator(
    a: float,
    b: float,
    operation: str
) -> str:
    """Open Windows Calculator and perform add, subtract,
    multiply, or divide on two numbers."""

    operators = {
        "add": "+",
        "subtract": "-",
        "multiply": "*",
        "divide": "/"
    }

    if operation not in operators:
        return "Error: Invalid operation."

    if operation == "divide" and b == 0:
        return "Error: Cannot divide by zero."

    # Start Windows Calculator
    subprocess.Popen(["calc.exe"])

    # Find the Calculator window
    calculator_window = None

    for attempt in range(15):
        windows = gw.getWindowsWithTitle("Calculator")

        if windows:
            calculator_window = windows[0]
            break

        time.sleep(0.5)

    if calculator_window is None:
        return "Error: Calculator window not found."

    # Activate Calculator
    try:
        if calculator_window.isMinimized:
            calculator_window.restore()

        calculator_window.activate()
        time.sleep(0.5)

    except Exception as error:
        return f"Error focusing Calculator: {error}"

    # Use standard calculator mode and clear previous input
    pyautogui.hotkey("alt", "1")
    pyautogui.press("esc")
    time.sleep(0.3)

    # Enter the calculation
    expression = (
        f"{a:g}{operators[operation]}{b:g}"
    )

    pyautogui.write(expression, interval=0.15)
    pyautogui.press("enter")

    return (
        f"Entered {expression} in Windows Calculator. "
        "Read the displayed result."
    )


# Initialize Llama 3.2
llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

# Register Windows Calculator as an AI tool
llm_with_tools = llm.bind_tools([windows_calculator])

messages = [
    SystemMessage(
        content=(
            "You are an AI assistant that controls "
            "Windows Calculator. Always use the "
            "windows_calculator tool for calculations. "
            "Do not claim to have read a result from "
            "the screen unless the tool supplies it."
        )
    ),
    HumanMessage(
        content="Open Windows Calculator and multiply 25 by 4."
    )
]

print("Asking Llama 3.2 to perform the calculation...")

response = llm_with_tools.invoke(messages)

print("Tool calls:", response.tool_calls)

if response.tool_calls:

    messages.append(response)

    for tool_call in response.tool_calls:

        if tool_call["name"] == "windows_calculator":

            result = windows_calculator.invoke(
                tool_call["args"]
            )

            print("Tool Result:", result)

            messages.append(
                ToolMessage(
                    content=str(result),
                    tool_call_id=tool_call["id"]
                )
            )

    final_response = llm.invoke(messages)

    print("AI Response:", final_response.content)

else:
    print("AI did not request a tool.")
    print(response.content)
