from utils.hf_client import HFClient
from modules.embeddings import EmbeddingGenerator
from modules.vector_store import VectorStore
from configs.prompts import CHATBOT_PROMPT, CHATBOT_SYSTEM_PROMPT
from configs.settings import CHUNK_SIZE, CHUNK_OVERLAP


class RAGPipeline:

    def __init__(self, store_dir: str = None):
        self.llm = HFClient()
        self.embedder = EmbeddingGenerator()
        self.vector_store = VectorStore(store_dir=store_dir)

    def chunk_text(self, text: str, chunk_size: int = CHUNK_SIZE, overlap: int = CHUNK_OVERLAP) -> list:
        """Split text into overlapping chunks for semantic search."""
        if not text or len(text) < chunk_size:
            return [text] if text else []
        
        chunks = []
        start = 0
        
        while start < len(text):
            end = min(start + chunk_size, len(text))
            chunk = text[start:end]
            chunks.append(chunk.strip())
            start = end - overlap if end < len(text) else len(text)
        
        return chunks

    def index_document(self, text: str) -> int:
        """Index medical report text into vector store. Returns number of chunks indexed."""
        chunks = self.chunk_text(text)
        if not chunks:
            return 0
        
        embeddings = self.embedder.embed_batch(chunks)
        self.vector_store.add(embeddings, chunks)
        self.vector_store.save()
        
        return len(chunks)

    def build_context(self, search_results: list) -> str:
        if not search_results:
            return ""

        context = ""
        for i, item in enumerate(search_results):
            context += f"\n[Excerpt {i+1}] {item['text']}"

        return context.strip()

    def query(self, user_query: str) -> dict:

        query_vector = self.embedder.embed_text(user_query)
        if not query_vector:
            return {
                "query": user_query,
                "context": "",
                "answer": "Invalid query.",
                "sources": []
            }

        results = self.vector_store.search(query_vector, top_k=3)
        print("🔍 FAISS TOTAL VECTORS:", self.vector_store.index.ntotal)
        print("🔍 RETRIEVED RESULTS:", results)
        # ✅ REAL FIX: treat empty retrieval properly
        context = self.build_context(results)

        retrieval_failed = len(results) == 0

        if retrieval_failed:
            prompt = f"""
You are a medical assistant AI.

No medical report context is available.
Answer carefully using general medical knowledge.

Question:
{user_query}
"""
        else:
            prompt = CHATBOT_PROMPT.format(
                context=context,
                question=user_query
            )

        answer = self.llm.generate(
            prompt,
            system_prompt=CHATBOT_SYSTEM_PROMPT,
            max_tokens=512,
            temperature=0.3
        )

        return {
            "query": user_query,
            "context": context,
            "answer": answer,
            "sources": results
        }   