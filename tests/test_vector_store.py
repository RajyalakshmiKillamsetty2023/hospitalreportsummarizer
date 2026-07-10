from modules.vector_store import VectorStore


def test_vector_store_add_and_search():

    store = VectorStore(dimension=384)

    embeddings = [
        [0.1] * 384,
        [0.2] * 384
    ]

    metadata = [
        "Patient has diabetes",
        "Normal blood report"
    ]

    store.add(embeddings, metadata)

    results = store.search([0.1] * 384, top_k=1)

    assert isinstance(results, list)
    assert len(results) > 0
    assert "text" in results[0]