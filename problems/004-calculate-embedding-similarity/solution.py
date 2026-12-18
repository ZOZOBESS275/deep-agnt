import numpy as np


def cosine_similarity(query, documents):
    """Cosine similarity between a query vector and each document vector."""
    up = documents @ query
    down = np.linalg.norm(query) * np.linalg.norm(documents,axis=1)

    if not np.any(down):
        return np.zeros_like(down)
    return np.divide(up,down)
    
