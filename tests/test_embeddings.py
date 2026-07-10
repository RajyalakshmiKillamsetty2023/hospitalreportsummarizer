from modules.embeddings import EmbeddingGenerator


def test_embedding_single_text():
    emb = EmbeddingGenerator()

    vector = emb.embed_text("patient has fever and cough")

    assert isinstance(vector, list)
    assert len(vector) > 0


def test_embedding_batch():
    emb = EmbeddingGenerator()

    vectors = emb.embed_batch([
        "diabetes report",
        "normal blood test"
    ])

    assert isinstance(vectors, list)
    assert len(vectors) == 2