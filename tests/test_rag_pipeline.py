from modules.rag_pipeline import RAGPipeline


class FakeEmbedder:
    def embed_text(self, text):
        return [0.1] * 384


class FakeIndex:
    """Mock FAISS index for testing."""
    def __init__(self):
        self.ntotal = 1


class FakeVectorStore:
    def __init__(self):
        self.index = FakeIndex()
    
    def search(self, query_vector, top_k=3):
        return [
            {"text": "Patient has diabetes and high glucose"}
        ]


class FakeLLM:
    def generate(self, prompt, system_prompt=None, max_tokens=512, temperature=0.3):
        return "Patient shows signs of diabetes."


def test_rag_pipeline_basic(monkeypatch):

    pipeline = RAGPipeline()

    pipeline.embedder = FakeEmbedder()
    pipeline.vector_store = FakeVectorStore()
    pipeline.llm = FakeLLM()

    result = pipeline.query("What is the patient's condition?")

    assert isinstance(result, dict)
    assert "answer" in result
    assert "context" in result