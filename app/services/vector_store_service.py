import faiss
import numpy as np

dimension = 1536
index = faiss.IndexFlatL2(dimension)

async def store_vectors(vectors, texts):
    vectors_np = np.array(vectors).astype("float32")
    index.add(vectors_np)

async def search_vectors(query_vector, k=3):
    query_np = np.array([query_vector]).astype("float32")
    distances, indices = index.search(query_np, k)
    return indices
