
import json
import shutil
from pathlib import Path
from datetime import datetime

ROOT = Path(__file__).resolve().parents[2]

REVIEW_FILE = (
    ROOT / "model-training/dataset/review/bhojpuri_review.jsonl"
)

# Records containing personal or sensitive information
SENSITIVE_IDS = {
    "bho-2",   # UPI details
    "bho-3",   # Child health information
    "bho-14",  # Debit-card/payment context
    "bho-18",  # UPI ID
}

def main():
    if not REVIEW_FILE.exists():
        print("Review file not found.")
        return

    backup = REVIEW_FILE.with_name(
        f"bhojpuri_review_backup_{datetime.now():%Y%m%d_%H%M%S}.jsonl"
    )

    shutil.copy2(REVIEW_FILE, backup)

    with REVIEW_FILE.open("r", encoding="utf-8") as file:
        records = [
            json.loads(line)
            for line in file if line.strip()
        ]

    for record in records:
        record["reviewed"] = True

        if record.get("id") in SENSITIVE_IDS:
            record["approved_for_rag"] = False
            record["review_status"] = "pending_privacy_review"
        else:
            record["approved_for_rag"] = True
            record["review_status"] = "approved"

    with REVIEW_FILE.open("w", encoding="utf-8") as file:
        for record in records:
            file.write(json.dumps(record, ensure_ascii=False) + "\n")

    approved = sum(r["approved_for_rag"] for r in records)

    print("Review update successful!")
    print("Total reviewed:", len(records))
    print("Approved for RAG:", approved)
    print("Pending privacy review:", len(records) - approved)
    print("Backup created:", backup.name)

if __name__ == "__main__":
    main()
