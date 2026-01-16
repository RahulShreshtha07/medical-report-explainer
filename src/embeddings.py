from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

# Load once (important for performance)
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")


def create_faiss_index(chunks: list):
    """
    Create FAISS index from text chunks.
    """
    embeddings = embedding_model.encode(chunks, convert_to_numpy=True)

    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(embeddings)

    return index, embeddings
