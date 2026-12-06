
import json
from pathlib import Path

DATASET_DIR = Path(__file__).parent / "dataset"

FILES = {
    "english.jsonl": "English",
    "hindi.jsonl": "Hindi",
    "bhojpuri.jsonl": "Bhojpuri"
}

REQUIRED_FIELDS = {
    "instruction",
    "input",
    "output",
    "language",
    "category",
    "status"
}

ALLOWED_STATUS = {"draft", "reviewed", "verified"}

total = 0
failed = False

for filename, expected_language in FILES.items():
    path = DATASET_DIR / filename

    if not path.exists():
        print(f"ERROR: Missing file: {filename}")
        failed = True
        continue

    count = 0

    with path.open(encoding="utf-8") as file:
        for line_number, line in enumerate(file, 1):
            try:
                item = json.loads(line)

                if not isinstance(item, dict):
                    raise ValueError("Each record must be a JSON object")

                missing = REQUIRED_FIELDS - item.keys()

                if missing:
                    raise ValueError(f"Missing fields: {missing}")

                if item["language"] != expected_language:
                    raise ValueError("Incorrect language label")

                if not item["instruction"].strip():
                    raise ValueError("Empty instruction")

                if not item["output"].strip():
                    raise ValueError("Empty output")

                if item["status"] not in ALLOWED_STATUS:
                    raise ValueError("Invalid status")

                count += 1

            except Exception as error:
                print(f"ERROR {filename}, line {line_number}: {error}")
                failed = True

    print(f"{filename}: {count} valid examples")
    total += count

print(f"\nTOTAL: {total} examples")
print("RESULT:", "FAILED" if failed else "PASSED")
