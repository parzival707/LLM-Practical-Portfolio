
from langchain_ollama import ChatOllama

# Connect to the locally installed Llama 3.2 model
llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

print("Connecting to Llama 3.2...")

# Send a question to the AI model
response = llm.invoke(
    "What is 25 multiplied by 4? Reply with only the answer."
)

print("AI Response:", response.content)
