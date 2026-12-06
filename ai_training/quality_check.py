
import json
from pathlib import Path
from collections import Counter

DATASET_DIR = Path(__file__).parent / "dataset"
languages = ["English", "Hindi", "Bhojpuri"]

all_questions = set()
total = 0
errors = 0

for language in languages:
    path = DATASET_DIR / f"{language.lower()}.jsonl"
    statuses = Counter()
    categories = Counter()

    print(f"\n--- {language} ---")

    with path.open(encoding="utf-8") as file:
        for line_number, line in enumerate(file, 1):
            item = json.loads(line)
            question = item["instruction"].strip()
            answer = item["output"].strip()

            if item["language"] != language:
                print(f"ERROR: Language mismatch at line {line_number}")
                errors += 1

            if not question or len(answer) < 15:
                print(f"ERROR: Empty or short content at line {line_number}")
                errors += 1

            if question in all_questions:
                print(f"WARNING: Duplicate question: {question}")
            all_questions.add(question)

            statuses[item["status"]] += 1
            categories[item["category"]] += 1
            total += 1

    print("Status counts:", dict(statuses))
    print("Category counts:", dict(categories))

print("\nTotal examples:", total)
print("Errors:", errors)

if errors == 0:
    print("QUALITY CHECK: PASSED")
else:
    print("QUALITY CHECK: NEEDS FIXING")
