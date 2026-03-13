AI Research Assistant
Overview
AI Research Assistant is a Generative AI application that allows users to ask questions based on a collection of documents. The system retrieves relevant information from a document knowledge base and generates answers using a local Large Language Model.

The application implements a Retrieval Augmented Generation (RAG) pipeline combined with an agent‑based reasoning framework. The backend is built using FastAPI and the user interface is implemented with Streamlit.

The system runs completely locally and does not require any paid cloud services.

Key Features
Document based question answering

Retrieval Augmented Generation (RAG)

Semantic search using vector embeddings

Agent based reasoning using LangChain

Local LLM inference using Ollama

FastAPI backend API

Streamlit user interface

Asynchronous request handling for concurrency

Fully local deployment

System Architecture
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
Project Structure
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
Directory Description
app/
Contains the core application logic including:

FastAPI backend

RAG pipeline

embeddings generation

agent framework

vector database interface

data/
Stores the documents used as the knowledge base for the system.

scripts/
Contains scripts for ingestion and testing system components.

ingest.py builds the vector database from documents

test_loader.py tests document loading

test_rag.py tests the RAG pipeline

test_agent.py tests the agent functionality

vector_store/
Contains the ChromaDB vector database and embedding index files generated during ingestion.

ui.py
Streamlit based user interface for interacting with the AI system.

requirements.txt
List of Python dependencies required to run the project.

Technologies Used
Python

FastAPI

Streamlit

LangChain

ChromaDB

Sentence Transformers

Ollama

Llama3

How the System Works
1. Document Processing
Documents are loaded from the data directory. The system extracts text from PDF files and splits the text into smaller chunks to enable efficient semantic search.

2. Embeddings Generation
Each text chunk is converted into a vector embedding using the model:

sentence-transformers/all-MiniLM-L6-v2
These embeddings represent the semantic meaning of the text.

3. Vector Database
The embeddings are stored in a ChromaDB vector database. When a user asks a question, the system performs similarity search to retrieve the most relevant document chunks.

4. Retrieval Augmented Generation (RAG)
The retrieved document chunks are provided to the language model as context. The language model then generates an answer based on both the user query and the retrieved information.

5. Agent Framework
A LangChain agent is used to decide how to answer the question. The agent can call tools such as document search before generating the final response.

6. Backend API
The AI system is exposed through a FastAPI backend.

Endpoint:

POST /ask
Request body:

{
  "question": "What is Generative AI?"
}
Response:

{
  "answer": "Generated response from the AI system"
}
7. User Interface
The Streamlit interface allows users to interact with the system by entering a question and receiving an AI generated response.

Installation
Clone the Repository
git clone [<repository-url>](https://github.com/khushbukakdiya/ai-research-assistant.git)
cd AI-RESEARCH-ASSISTANT
Create Virtual Environment
python -m venv venv
Activate the environment.

Windows

venv\Scripts\activate
Linux / Mac

source venv/bin/activate
Install Dependencies
pip install -r requirements.txt
Install Ollama
Download Ollama from:

https://ollama.com
Pull the model:

ollama pull llama3
Data Preparation
Place PDF documents inside the data directory.

Run the ingestion pipeline:

python scripts/ingest.py
This will create the vector database inside the vector_store directory.

Running the Application
Start Backend
uvicorn app.main:app
API will run at

http://127.0.0.1:8000
Start User Interface
Open a new terminal and run

streamlit run ui.py
Application will open at

http://localhost:8501
Concurrency Handling
The FastAPI backend uses asynchronous execution with asyncio to prevent blocking operations during model inference. This allows the system to handle multiple requests concurrently.

Conclusion
This project demonstrates an end‑to‑end Generative AI system using Retrieval Augmented Generation, vector databases, agent frameworks, and asynchronous microservices. The architecture enables efficient document retrieval and intelligent response generation using a local large language model.

