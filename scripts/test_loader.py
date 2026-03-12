import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from app.document_loader import load_documents

docs = load_documents()

print("Total chunks:", len(docs))
print(docs[0])