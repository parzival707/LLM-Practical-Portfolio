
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


@tool
def windows_calculator(a: float, b: float, operation: str) -> str:
    """Open Windows Calculator and perform arithmetic.
    Supports +, -, *, /, add, subtract, multiply, divide.
    """

    print("UPDATED CALCULATOR TOOL IS RUNNING")
    print("Received operation:", repr(operation))

    # Accept mathematical symbols and operation names
    operators = {
        "+": "+",
        "add": "+",
        "-": "-",
        "subtract": "-",
        "*": "*",
        "multiply": "*",
        "x": "*",
        "/": "/",
        "divide": "/"
    }

    operation = str(operation).strip().lower()
    symbol = operators.get(operation)

    if symbol is None:
        return f"Unsupported operation: {operation}"

    a = float(a)
    b = float(b)

    if symbol == "/" and b == 0:
        return "Cannot divide by zero."

    # Open Windows Calculator
    subprocess.Popen(["calc.exe"])

    calculator = None

    for _ in range(20):
        windows = gw.getWindowsWithTitle("Calculator")

        if windows:
            calculator = windows[0]
            break

        time.sleep(0.5)

    if calculator is None:
        return "Calculator window was not found."

    try:
        if calculator.isMinimized:
            calculator.restore()

        calculator.activate()
        time.sleep(1)

        # Switch to Standard mode and clear
        pyautogui.hotkey("alt", "1")
        time.sleep(0.3)
        pyautogui.press("esc")

        # Enter the calculation
        expression = f"{a:g}{symbol}{b:g}"

        pyautogui.write(expression, interval=0.2)
        pyautogui.press("enter")

        return (
            f"Entered {expression} in Windows Calculator. "
            "Check the Calculator window for the result."
        )

    except Exception as error:
        return f"Calculator automation failed: {error}"


# Initialize AI
llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

# Register the tool
ai = llm.bind_tools([windows_calculator])

messages = [
    SystemMessage(
        content=(
            "You are an AI calculator assistant. "
            "Always use the windows_calculator tool "
            "when the user requests a calculation."
        )
    ),
    HumanMessage(
        content="Open Windows Calculator and calculate 25 multiplied by 4."
    )
]

print("Starting updated calculator agent...")

response = ai.invoke(messages)

print("AI Tool Calls:", response.tool_calls)

if response.tool_calls:

    messages.append(response)

    for call in response.tool_calls:

        result = windows_calculator.invoke(call["args"])

        print("Tool Result:", result)

        messages.append(
            ToolMessage(
                content=str(result),
                tool_call_id=call["id"]
            )
        )

    final = llm.invoke(messages)
    print("AI Response:", final.content)

else:
    print("No calculator tool was called.")
    print(response.content)
