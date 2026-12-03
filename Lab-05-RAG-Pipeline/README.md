# Lab 05 — Retrieval-Augmented Generation (RAG) Pipeline

**Module:** PUSL 3205 — Large Language Models and Generative AI  
**Lab topic:** RAG architecture / University Knowledge Assistant  
**Status:** Starter implementation; complete the experiment and fill in real observations after testing.

## Objective

Build a local PDF question-answering assistant with **Python, LangChain, ChromaDB, Ollama, and Streamlit**. Extend it to accept **multiple PDFs uploaded by the user**.

## Architecture

```text
Local / uploaded PDFs → PyMuPDF → text chunks → Qwen embedding model
                                              ↓
                                        Chroma vector DB
                                              ↓
User question → Qwen query embedding → relevant chunks → Llama 3.2 → grounded answer
                                                            ↓
                                                    Streamlit interface
```

## Project structure

- `ingest.py` — load PDF pages, split text into chunks, rebuild local ChromaDB
- `rag_pipeline.py` — retrieve source chunks and answer using local Ollama LLM
- `app.py` — Streamlit app to upload multiple PDFs, re-index, ask questions, inspect sources
- `config.py` — shared relative paths and model names
- `data/pdfs/` — place PDF documents here locally (not tracked in GitHub)
- `data/chroma_db/` — generated local vector database (not tracked in GitHub)
- `results/`, `screenshots/` — experimental evidence

## Local setup on Windows

Open PowerShell in the `Lab-05-RAG-Pipeline` folder.

```powershell
py -3.12 -m venv rag_env
.\rag_env\Scripts\python.exe -m pip install --upgrade pip
.\rag_env\Scripts\python.exe -m pip install -r requirements.txt
```

This uses an explicit virtual-environment Python path to avoid PowerShell script execution-policy errors. The lecturer's handout also lists `sentence-transformers`; it is not necessary for this implementation because embeddings are generated through **Ollama** instead.

Install and start [Ollama](https://ollama.com/) if not already installed. Confirm the required local models:

```powershell
ollama list
ollama pull llama3.2:3b
ollama pull qwen3-embedding:0.6b
```

Do not re-pull models already present.

## Run the lab

1. Add one or more **text-based** PDF files to `data/pdfs/` (or upload through the app).
2. Build the index from the command line:

```powershell
.\rag_env\Scripts\python.exe ingest.py
```

3. Test the text RAG pipeline:

```powershell
.\rag_env\Scripts\python.exe rag_pipeline.py
```

4. Open the UI (automatically opens a local browser tab):

```powershell
.\rag_env\Scripts\python.exe -m streamlit run app.py
```

In Streamlit, upload multiple PDFs, click **Save uploaded PDFs**, then click **Rebuild document index**, and ask your question.

**Privacy:** Do not upload restricted university/student documents to a public repository. Input PDFs and locally generated vectors are ignored by Git. Text-only PDFs work best; image-only scanned PDFs are not OCR'd in this starter.

## Tasks and implementation

- [ ] Create Python environment and install required packages
- [ ] Verify Ollama Llama and embedding models
- [ ] Ingest one PDF into ChromaDB
- [ ] Implement a retrieval-augmented question-answer pipeline
- [ ] Build the Streamlit chat interface
- [ ] Upload multiple PDF files and re-index
- [ ] Test answers with several grounded questions and collect evidence
- [ ] Add observations, screenshots, and learning outcomes to the portfolio

## Results / evidence (complete with your *actual* results)

| Question asked | PDF source | What happened? | Accurate? |
|---|---|---|---|
| _Add your question_ | _file and page_ | _paste real result_ | _your assessment_ |

Save screenshots into `screenshots/`. Do not claim experiments were completed until run locally.

## Observations (to fill out after running)

- **Retrieval quality:** [Which document chunks were found?]
- **Answer quality:** [Did Llama answer only from PDFs?]
- **Limitations:** [Any hallucinations, wrong citations, scanned PDFs, slow responses?]
- **Effect of adding PDFs:** [Did retrieval work across multiple documents?]

## Learning outcomes

The goal is to understand document ingestion, chunking, embeddings, vector databases, semantic retrieval, grounded generation, and building a simple PDF-upload interface.

## AI assistance disclosure

This starter was prepared with ChatGPT assistance. Review, execute, modify and document actual results yourself in accordance with the assessment's AI-use and citation requirements.

## Lecturer lab reference

PUSL 3205, **Lab Sheet 5**: RAG Architecture. The handout also describes an advanced **group activity** comparing enhanced RAG architectures. This project implements the **basic RAG and multi-PDF upload task** only; the enhanced group experiment, architecture comparison, and evaluation dataset are not included.
