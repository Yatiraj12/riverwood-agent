# app/rag/retriever.py

from app.rag.embedder import get_embeddings
from app.rag.vector_store import load_index

index, documents = load_index()


def retrieve_context(query, top_k=3):
    """
    Retrieve relevant documents for a query
    """

    if index is None:
        return ""

    query_embedding = get_embeddings([query])

    distances, indices = index.search(query_embedding, top_k)

    results = []

    for i in indices[0]:
        if i < len(documents):
            results.append(documents[i])

    return "\n".join(results)