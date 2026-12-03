Lab 5: Retrieval Augmented Generation (RAG)

Module : PUSL 3205 Large Language Models and Generative AI

1. Objective

The objective of this lab is to understand how AI can read information from documents and use it to answer questions.

2. Tools and Technologies Used

Python, Ollama, Llama 3.2, LangChain, ChromaDB, Streamlit and PyMuPDF.

3. Tasks and Implementation

Created a Python project that allows users to upload PDF documents and ask questions about their content.

The system reads the documents and divides the text into smaller sections. These sections are converted into numbers called embeddings and stored in ChromaDB.

When a user asks a question, the system searches for related information and sends it to the AI model to generate an answer.

A simple Streamlit interface was also prepared for uploading documents and asking questions.

4. Results and Evidence

The Python environment was created and the required libraries were installed.

ChromaDB was checked successfully, and the project files were prepared for document reading, searching and answering questions.

The project includes the Python code and the required setup instructions.

5. Observations and Challenges

I learned that AI models can use external documents to answer questions instead of depending only on their existing knowledge.

I also understood that the quality of the answers depends on the information retrieved from the documents.

Setting up the Python environment and managing the required libraries were important parts of this lab.

6. Learning Outcomes

Through this lab, I learned how to prepare documents for AI, use embeddings, store information in ChromaDB and create a RAG application using Python.

7. Conclusion

This lab helped me understand how AI can use information from PDF documents to support question answering and provide more useful responses.
