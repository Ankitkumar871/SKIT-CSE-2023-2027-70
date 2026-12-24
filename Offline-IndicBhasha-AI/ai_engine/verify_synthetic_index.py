import sqlite3
import json

connection = sqlite3.connect("data/indicbhasha.db")

rows = connection.execute(
    "SELECT id, embedding, metadata FROM documents WHERE collection = ?",
    ("bhojpuri_synthetic_candidates",)
).fetchall()

print("Total vectors:", len(rows))

for row in rows[:3]:
    embedding = json.loads(row[1])
    metadata = json.loads(row[2])

    print("ID:", row[0])
    print("Dimensions:", len(embedding))
    print("Status:", metadata.get("status"))
    print("---")

valid = (
    len(rows) == 26
    and all(len(json.loads(row[1])) == 384 for row in rows)
)

print("Verification:", "SUCCESS" if valid else "CHECK FAILED")

connection.close()
