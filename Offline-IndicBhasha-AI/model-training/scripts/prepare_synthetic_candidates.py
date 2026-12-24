import sys
import json
from pathlib import Path

sys.path.insert(0, "model-training/scripts")
from download_bhojpuri import api_get, DATASET

data = api_get("rows", {
    "dataset": DATASET,
    "config": "default",
    "split": "train_synthetic",
    "offset": 0,
    "length": 20
})

output = Path("model-training/dataset/candidates/bhojpuri_synthetic_candidates.jsonl")
output.parent.mkdir(parents=True, exist_ok=True)

sensitive_terms = [
    "debit", "credit", "card", "account", "upi",
    "बैंक", "खाता", "डेबिट", "कार्ड", "खात", "भीम ऐप",
    "रुपिया भेज", "पैसा भेज", "खाता नंबर"
]

count = 0
excluded = 0

with output.open("w", encoding="utf-8") as f:
    for index, item in enumerate(data.get("rows", [])):
        row = item.get("row", {})

        for field in ("prompt_text", "text"):
            sentence = str(row.get(field) or "").strip()
            if not sentence:
                continue

            sensitive = any(term in sentence.lower() for term in sensitive_terms)

            record = {
                "id": f"syn-{index}-{field}",
                "text": sentence if not sensitive else "",
                "language": "bhojpuri",
                "source": DATASET,
                "split": "train_synthetic",
                "source_record_index": index,
                "source_field": field,
                "reviewed": False,
                "approved_for_rag": False,
                "status": "excluded_sensitive" if sensitive else "pending_review"
            }

            f.write(json.dumps(record, ensure_ascii=False) + "\n")
            count += 1
            excluded += int(sensitive)

print("Candidate file created:", output)
print("Total candidates:", count)
print("Excluded sensitive:", excluded)
print("Pending review:", count - excluded)
print("Approved:", 0)
