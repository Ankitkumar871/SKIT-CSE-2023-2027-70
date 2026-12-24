
import json
import shutil
from pathlib import Path
from datetime import datetime

path = Path("model-training/dataset/review/bhojpuri_review.jsonl")

# Create a timestamped backup before modifying anything
backup = path.with_name(
    f"bhojpuri_review_backup_before_sqlite_{datetime.now():%Y%m%d_%H%M%S}.jsonl"
)
shutil.copy2(path, backup)

with path.open(encoding="utf-8") as f:
    rows = [json.loads(line) for line in f if line.strip()]

corrections = {
    "bho-5": "एक गणेश भगवान आ लक्ष्मी जी के मूर्ति सजावट खातिर।",
    "bho-10": "आधार सक्षम भुगतान प्रणाली से पैसा कैसे भेजल जाला?",
    "bho-12": "भीम ऐप के उपयोग करके अपना एक हजार रुपया के डीटीएच रिचार्ज बिल भर दीं।",
    "bho-13": "हमार नाम ... ह। हम ... गाँव में ब्याह कर आइल बानी। हमार पति खेत में फरसा चलावेले आ खेत के बुआई-जुताई करेले।"
}

updated = []

for record in rows:
    record_id = record.get("id")

    if record_id in corrections:
        record["corrected_text"] = corrections[record_id]
        record["reviewed"] = True
        record["approved_for_rag"] = True
        record["review_status"] = "approved_corrected"
        updated.append(record_id)

    elif record_id == "bho-6":
        record["approved_for_rag"] = False
        record["review_status"] = "excluded_money_transfer"
        updated.append(record_id)

if set(corrections) - set(updated):
    raise ValueError("Some correction IDs were not found.")

with path.open("w", encoding="utf-8") as f:
    for record in rows:
        f.write(json.dumps(record, ensure_ascii=False) + "\n")

print("Backup:", backup)
print("Updated records:", updated)
print("Total records:", len(rows))
print("Approved:", sum(r.get("approved_for_rag") is True for r in rows))
