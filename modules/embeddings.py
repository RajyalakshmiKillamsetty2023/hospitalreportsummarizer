from sentence_transformers import SentenceTransformer
from configs.settings import EMBEDDING_MODEL


class EmbeddingGenerator:

    def __init__(self):
        self.model = SentenceTransformer(EMBEDDING_MODEL)

    def embed_text(self, text: str) -> list:
        if not text or not isinstance(text, str):
            return []
        return self.model.encode(text).tolist()

    def embed_batch(self, texts: list) -> list:
        if not texts:
            return []
        return self.model.encode(texts).tolist()
