import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]

SOURCE = (
    ROOT / "model-training" / "dataset" /
    "processed" / "bhojpuri" / "bhojpuri_processed.jsonl"
)

OUTPUT = (
    ROOT / "model-training" / "dataset" /
    "review" / "bhojpuri_review.jsonl"
)


def main():
    if not SOURCE.exists():
        raise FileNotFoundError(f"Source not found: {SOURCE}")

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)

    count = 0

    with SOURCE.open("r", encoding="utf-8") as source:
        with OUTPUT.open("w", encoding="utf-8") as target:
            for line in source:
                if not line.strip():
                    continue

                record = json.loads(line)

                review_record = {
                    "id": f"bho-{record['row_index']}",
                    "text": record.get("text", ""),
                    "language": "bhojpuri",
                    "source": record.get("source", ""),
                    "reviewed": False,
                    "approved_for_rag": False,
                    "review_status": "pending",
                    "corrected_text": ""
                }

                target.write(
                    json.dumps(review_record, ensure_ascii=False) + "\n"
                )

                count += 1

    print("Review file created successfully.")
    print("Total records:", count)
    print("Output:", OUTPUT)


if __name__ == "__main__":
    main()