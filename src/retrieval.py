from sentence_transformers import SentenceTransformer

# Same model as embeddings
retrieval_model = SentenceTransformer("all-MiniLM-L6-v2")


def retrieve_relevant_chunks(query: str, chunks: list, index, top_k: int = 3):
    """
    Retrieve top-k most relevant chunks using vector similarity.
    """
    query_embedding = retrieval_model.encode([query], convert_to_numpy=True)
    distances, indices = index.search(query_embedding, top_k)

    return [chunks[i] for i in indices[0]]
