import json
from pathlib import Path

from ai_engine.embedding_service import Embedder
from ai_engine.vector_store import Stores

INPUT = Path("model-training/dataset/candidates/bhojpuri_synthetic_candidates.jsonl")
COLLECTION = "bhojpuri_synthetic_candidates"

def main():
    if not INPUT.exists():
        raise FileNotFoundError(f"Candidate file not found: {INPUT}")

    candidates = []
    with INPUT.open("r", encoding="utf-8") as f:
        for line in f:
            if not line.strip():
                continue

            record = json.loads(line)

            if (
                record.get("status") == "pending_review"
                and record.get("text", "").strip()
            ):
                candidates.append(record)

    if not candidates:
        print("No pending candidates found.")
        return

    embedder = Embedder()
    store = Stores()

    try:
        texts = [r["text"] for r in candidates]
        embeddings = embedder.encode(texts)

        ids = [r["id"] for r in candidates]

        metadatas = [
            {
                "source": r["source"],
                "split": r["split"],
                "source_record_index": r["source_record_index"],
                "source_field": r["source_field"],
                "language": r["language"],
                "reviewed": False,
                "approved_for_rag": False,
                "status": "pending_review"
            }
            for r in candidates
        ]

        store.add(COLLECTION, ids, texts, embeddings, metadatas)

        total = store.connection.execute(
            "SELECT COUNT(*) FROM documents WHERE collection = ?",
            (COLLECTION,)
        ).fetchone()[0]

        print("VECTOR INDEXING: SUCCESS")
        print("New candidates indexed:", len(candidates))
        print("Total staging vectors:", total)
        print("Collection:", COLLECTION)
        print("Existing approved collection remains untouched.")

    finally:
        store.close()

if __name__ == "__main__":
    main()
