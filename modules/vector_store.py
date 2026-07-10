import os
import pickle
import faiss
import numpy as np
from configs.settings import VECTOR_DIR


class VectorStore:

    def __init__(self, dimension: int = 384, store_dir: str = None):
        self.dimension = dimension
        self.store_dir = store_dir or VECTOR_DIR
        os.makedirs(self.store_dir, exist_ok=True)
        self.index_path = os.path.join(self.store_dir, "faiss.index")
        self.meta_path = os.path.join(self.store_dir, "metadata.pkl")
        self.index = faiss.IndexFlatL2(self.dimension)
        self.metadata = []
        self._load()

    def reset(self):
        self.index = faiss.IndexFlatL2(self.dimension)
        self.metadata = []
        if os.path.exists(self.index_path):
            os.remove(self.index_path)
        if os.path.exists(self.meta_path):
            os.remove(self.meta_path)

    def add(self, embeddings: list, metadata: list):
        if not embeddings:
            return
        vectors = np.array(embeddings).astype("float32")
        if vectors.ndim == 1:
            vectors = vectors.reshape(1, -1)
        self.index.add(vectors)
        self.metadata.extend(metadata)

    def search(self, query_vector: list, top_k: int = 3) -> list:
        if self.index.ntotal == 0:
            return []
        query = np.array([query_vector]).astype("float32")
        distances, indices = self.index.search(query, min(top_k, self.index.ntotal))
        results = []
        for i, idx in enumerate(indices[0]):
            if 0 <= idx < len(self.metadata):
                results.append({
                    "text":  self.metadata[idx],
                    "score": float(distances[0][i])
                })
        return results

    def save(self):
        faiss.write_index(self.index, self.index_path)
        with open(self.meta_path, "wb") as f:
            pickle.dump(self.metadata, f)

    def _load(self):
        if os.path.exists(self.index_path) and os.path.exists(self.meta_path):
            try:
                self.index = faiss.read_index(self.index_path)
                with open(self.meta_path, "rb") as f:
                    self.metadata = pickle.load(f)
            except Exception:
                self.reset()
        else:
            self.reset()
