
from .config import DATA
from .dataset_io import read_jsonl
from .embedding_service import Embedder
from .vector_store import Stores


def main():
    embedder = Embedder()
    stores = Stores()

    language_path = DATA / "review" / "bhojpuri_review.jsonl"
    knowledge_path = DATA / "knowledge.jsonl"

    language_records = read_jsonl(language_path)
    knowledge_records = read_jsonl(knowledge_path)

    def index_records(records, collection, kind):
        selected = []

        for i, record in enumerate(records):
            if record.get("approved_for_rag") is not True:
                continue

            if kind == "language" and record.get("reviewed") is not True:
                continue

            # Exclude incomplete record until human correction
            if record.get("id") == "bho-19":
                continue

            text = (
                record.get("corrected_text")
                or record.get("text")
                or record.get("bhojpuri")
                or record.get("content")
            )

            if not isinstance(text, str) or not text.strip():
                continue

            metadata = {
                key: str(value)
                for key, value in record.items()
                if key not in {
                    "text", "content", "bhojpuri", "corrected_text"
                }
            }

            selected.append((
                str(record.get("id", f"{kind}-{i}")),
                text.strip(),
                metadata
            ))

        if selected:
            texts = [item[1] for item in selected]

            stores.add(
                collection,
                [item[0] for item in selected],
                texts,
                embedder.encode(texts),
                [item[2] for item in selected]
            )

        print(f"{kind}: indexed {len(selected)} records")

    try:
        index_records(
            language_records,
            stores.language,
            "language"
        )

        index_records(
            knowledge_records,
            stores.knowledge,
            "knowledge"
        )
    finally:
        stores.close()


if __name__ == "__main__":
    main()
