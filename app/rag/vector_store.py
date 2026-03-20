# app/rag/vector_store.py

import faiss
import pickle
import os

INDEX_PATH = "data/faiss_index/index.faiss"
META_PATH = "data/faiss_index/index.pkl"


def save_index(index, documents):
    """
    Save FAISS index and document mapping
    """

    os.makedirs("data/faiss_index", exist_ok=True)

    faiss.write_index(index, INDEX_PATH)

    with open(META_PATH, "wb") as f:
        pickle.dump(documents, f)


def load_index():
    """
    Load FAISS index
    """

    if not os.path.exists(INDEX_PATH):
        return None, None

    index = faiss.read_index(INDEX_PATH)

    with open(META_PATH, "rb") as f:
        documents = pickle.load(f)

    return index, documents