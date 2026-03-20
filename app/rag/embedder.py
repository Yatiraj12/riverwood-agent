# app/rag/embedder.py

from sentence_transformers import SentenceTransformer

# Lightweight embedding model (~22MB)
MODEL_NAME = "sentence-transformers/paraphrase-MiniLM-L3-v2"

embedding_model = SentenceTransformer(MODEL_NAME)


def get_embeddings(texts):
    """
    Convert text list into embeddings
    """
    return embedding_model.encode(texts)