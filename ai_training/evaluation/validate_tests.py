
import json
from pathlib import Path
from collections import Counter

DATA_FILE = Path(__file__).parent / "test_questions.jsonl"

languages = Counter()
questions = set()
errors = 0
total = 0

with DATA_FILE.open(encoding="utf-8") as file:
    for line_number, line in enumerate(file, 1):
        if not line.strip():
            continue

        try:
            item = json.loads(line)
        except json.JSONDecodeError:
            print(f"Invalid JSON at line {line_number}")
            errors += 1
            continue

        total += 1
        language = item.get("language")
        question = item.get("instruction", "").strip()
        expected = item.get("expected_facts", [])

        if language not in ["English", "Hindi", "Bhojpuri"]:
            print(f"Invalid language at line {line_number}")
            errors += 1

        if not question:
            print(f"Missing question at line {line_number}")
            errors += 1

        if not isinstance(expected, list) or not expected:
            print(f"Missing expected facts at line {line_number}")
            errors += 1

        if question in questions:
            print(f"Duplicate question: {question}")

        questions.add(question)
        languages[language] += 1

print("\n--- Evaluation Dataset Report ---")
print("Total questions:", total)
print("Language distribution:", dict(languages))
print("Errors:", errors)

if total == 9 and all(languages[x] == 3 for x in
                      ["English", "Hindi", "Bhojpuri"]) and errors == 0:
    print("EVALUATION DATASET: PASSED")
else:
    print("EVALUATION DATASET: NEEDS REVIEW")
