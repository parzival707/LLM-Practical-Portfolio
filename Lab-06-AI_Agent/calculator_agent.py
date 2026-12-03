
from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    ToolMessage
)

# Step 1: Create a calculator tool
@tool
def calculate(a: float, b: float, operation: str) -> str:
    """Calculate two numbers using add, subtract, multiply, or divide."""

    if operation == "add":
        result = a + b
    elif operation == "subtract":
        result = a - b
    elif operation == "multiply":
        result = a * b
    elif operation == "divide":
        if b == 0:
            return "Error: Cannot divide by zero."
        result = a / b
    else:
        return "Error: Invalid operation."

    return str(result)


# Step 2: Initialize the AI model
llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

# Step 3: Register the calculator tool
llm_with_tools = llm.bind_tools([calculate])

# Step 4: Create the conversation
messages = [
    SystemMessage(
        content="You are a calculator assistant. "
                "Always use the calculate tool for arithmetic."
    ),
    HumanMessage(
        content="Calculate 25 multiplied by 4."
    )
]

# Step 5: Ask the AI which tool to use
response = llm_with_tools.invoke(messages)

print("AI tool calls:", response.tool_calls)

# Step 6: Execute the requested tool
if response.tool_calls:

    messages.append(response)

    for tool_call in response.tool_calls:

        if tool_call["name"] == "calculate":

            result = calculate.invoke(
                tool_call["args"]
            )

            print("Calculator result:", result)

            messages.append(
                ToolMessage(
                    content=str(result),
                    tool_call_id=tool_call["id"]
                )
            )

    # Step 7: Ask the AI to explain the result
    final_response = llm.invoke(messages)

    print("AI Final Answer:", final_response.content)

else:
    print("AI did not request a calculator tool.")
    print("AI response:", response.content)
