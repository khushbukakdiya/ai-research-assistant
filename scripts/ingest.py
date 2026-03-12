import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app.document_loader import load_documents
from app.vector_store import create_vector_store

print("Loading documents...")

docs = load_documents()

print("Creating vector database...")

db = create_vector_store(docs)

print("Vector database created successfully!")