# AI Research Assistant

## Overview
AI Research Assistant is a Generative AI application that allows users to ask questions based on a collection of documents. The system retrieves relevant information from a document knowledge base and generates answers using a local Large Language Model.

The application implements a Retrieval Augmented Generation (RAG) pipeline combined with an agent‑based reasoning framework. The backend is built using FastAPI and the user interface is implemented with Streamlit.

The system runs completely locally and does not require any paid cloud services.

---

## Key Features

- Document based question answering
- Retrieval Augmented Generation (RAG)
- Semantic search using vector embeddings
- Agent based reasoning using LangChain
- Local LLM inference using Ollama
- FastAPI backend API
- Streamlit user interface
- Asynchronous request handling for concurrency
- Fully local deployment

---
## System Architecture

```text
                User Interface
                   (Streamlit)
                        │
                        ▼
                 FastAPI Backend
                        │
                        ▼
            Agent Framework (LangChain)
                        │
                        ▼
                 RAG Pipeline
                        │
                        ▼
             Vector Database (ChromaDB)
                        │
                        ▼
     Embeddings Model (Sentence Transformers)
                        │
                        ▼
           Local LLM (Llama3 via Ollama)
```
---


## Project Structure

```text
AI-RESEARCH-ASSISTANT
│
├── app
│   ├── agent.py
│   ├── document_loader.py
│   ├── embeddings.py
│   ├── main.py
│   ├── rag_chain.py
│   └── vector_store.py
│
├── data
│
├── scripts
│   ├── ingest.py
│   ├── test_agent.py
│   ├── test_loader.py
│   └── test_rag.py
│
├── vector_store
│   ├── chroma.sqlite3
│   └── vector index files
│
├── ui.py
├── requirements.txt
└── README.md
```

---

## Directory Description

### app
Contains the main application logic including:
- FastAPI backend
- RAG pipeline
- embeddings generation
- agent framework
- vector database interface

### data
Stores the documents used as the knowledge base.

### scripts
Contains scripts used for testing and ingestion.

- ingest.py – builds the vector database
- test_loader.py – tests document loading
- test_rag.py – tests the RAG pipeline
- test_agent.py – tests the agent system

### vector_store
Stores the ChromaDB vector database created during ingestion.

### ui.py
Streamlit user interface for interacting with the system.

---

## Technologies Used

- Python
- FastAPI
- Streamlit
- LangChain
- ChromaDB
- Sentence Transformers
- Ollama
- Llama3

---

## How the System Works

### 1. Document Processing
PDF files are loaded from the data directory. The text is extracted and split into smaller chunks.

### 2. Embeddings Generation
Each text chunk is converted into vector embeddings using:

sentence-transformers/all-MiniLM-L6-v2

### 3. Vector Database
Embeddings are stored inside ChromaDB to allow similarity search.

### 4. Retrieval Augmented Generation
Relevant document chunks are retrieved and passed to the language model as context.

### 5. Agent Framework
LangChain agent decides how to answer the query and can call document search tools.

### 6. Backend API
The FastAPI server exposes an endpoint for question answering.

Endpoint:

POST /ask

Example request:

{
 "question": "What is Generative AI?"
}

---

## Installation

### Clone Repository
git clone <repository-url>
cd AI-RESEARCH-ASSISTANT


### Create Virtual Environment
python -m venv venv


Activate environment

Windows
venv\Scripts\activate


Linux / Mac
source venv/bin/activate


### Install Dependencies
pip install -r requirements.txt


---

## Install Ollama

Download Ollama

https://ollama.com

Pull model
ollama pull llama3


---

## Data Preparation

Place PDF documents inside the `data` directory.

Run ingestion:
python scripts/ingest.py


---

## Running the Application

Start backend
uvicorn app.main:app


Open API
http://127.0.0.1:8000


Start UI
streamlit run ui.py


Open browser
http://localhost:8501


---

## Concurrency Handling
FastAPI uses asynchronous execution with asyncio so multiple requests can be processed without blocking.

---

## Conclusion
This project demonstrates a complete Generative AI pipeline using RAG, vector databases, agent frameworks, and local LLM inference.