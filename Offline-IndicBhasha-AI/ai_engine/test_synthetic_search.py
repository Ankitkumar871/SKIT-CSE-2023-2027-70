from ai_engine.embedding_service import Embedder
from ai_engine.vector_store import Stores

embedder = Embedder()
store = Stores()

try:
    question = "हम सुबह उठकर चाय बनावत बानी"
    vector = embedder.encode([question])[0]

    results = store.query(
        "bhojpuri_synthetic_candidates",
        vector,
        n=5
    )

    print("QUERY:", question)
    print("\nTOP 5 SIMILAR RESULTS")

    for i, result in enumerate(results, 1):
        print(f"\n{i}. Score: {result['score']:.4f}")
        print("Text:", result["text"])
        print("Source:", result["metadata"]["source_field"])
        print("Status:", result["metadata"]["status"])

finally:
    store.close()
