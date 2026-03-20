# app/rag/ingest.py

import faiss
import numpy as np

from app.rag.embedder import get_embeddings
from app.rag.vector_store import save_index

DOCUMENT_PATH = "data/documents/riverwood_knowledge.txt"


def load_documents():
    """
    Load and split knowledge document
    """

    with open(DOCUMENT_PATH, "r", encoding="utf-8") as f:
        text = f.read()

    chunks = text.split("\n\n")

    return [chunk.strip() for chunk in chunks if chunk.strip()]


def build_index():
    """
    Build FAISS index
    """

    documents = load_documents()

    embeddings = get_embeddings(documents)

    embeddings = np.array(embeddings).astype("float32")

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(dimension)

    index.add(embeddings)

    save_index(index, documents)

    print("✅ FAISS index created successfully")


if __name__ == "__main__":
    build_index()