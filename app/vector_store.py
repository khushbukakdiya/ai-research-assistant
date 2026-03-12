from langchain_community.vectorstores import Chroma
from app.embeddings import get_embeddings

VECTOR_DB_PATH = "vector_store"

def create_vector_store(documents):
    embeddings = get_embeddings()

    db = Chroma.from_documents(
        documents,
        embeddings,
        persist_directory=VECTOR_DB_PATH
    )

    db.persist()
    return db