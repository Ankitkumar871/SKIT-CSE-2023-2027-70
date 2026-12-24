
import sqlite3
import json
import math
from pathlib import Path

from .config import ROOT


DB_DIR = ROOT / "data"
DB_DIR.mkdir(parents=True, exist_ok=True)

DB_PATH = DB_DIR / "indicbhasha.db"


class Stores:
    def __init__(self):
        self.connection = sqlite3.connect(DB_PATH)

        self.connection.execute("""
            CREATE TABLE IF NOT EXISTS documents (
                collection TEXT NOT NULL,
                id TEXT NOT NULL,
                document TEXT NOT NULL,
                embedding TEXT NOT NULL,
                metadata TEXT,
                PRIMARY KEY (collection, id)
            )
        """)

        self.connection.commit()

        self.language = "bhojpuri_language"
        self.knowledge = "knowledge"

    def add(self, collection, ids, texts, embeddings, metadatas):
        if not ids:
            return

        records = [
            (
                collection,
                doc_id,
                text,
                json.dumps(embedding),
                json.dumps(metadata, ensure_ascii=False)
            )
            for doc_id, text, embedding, metadata
            in zip(ids, texts, embeddings, metadatas)
        ]

        self.connection.executemany("""
            INSERT INTO documents
            (collection, id, document, embedding, metadata)
            VALUES (?, ?, ?, ?, ?)
            ON CONFLICT(collection, id)
            DO UPDATE SET
                document = excluded.document,
                embedding = excluded.embedding,
                metadata = excluded.metadata
        """, records)

        self.connection.commit()

    def query(self, collection, embedding, n=4):
        rows = self.connection.execute("""
            SELECT document, embedding, metadata
            FROM documents
            WHERE collection = ?
        """, (collection,)).fetchall()

        if not rows:
            return []

        def cosine_similarity(a, b):
            dot = sum(x * y for x, y in zip(a, b))
            norm_a = math.sqrt(sum(x * x for x in a))
            norm_b = math.sqrt(sum(y * y for y in b))

            if norm_a == 0 or norm_b == 0:
                return 0.0

            return dot / (norm_a * norm_b)

        results = []

        for document, stored_embedding, metadata in rows:
            vector = json.loads(stored_embedding)

            if len(vector) != len(embedding):
                continue

            score = cosine_similarity(embedding, vector)

            results.append({
                "text": document,
                "metadata": json.loads(metadata or "{}"),
                "score": score
            })

        results.sort(
            key=lambda item: item["score"],
            reverse=True
        )

        return results[:n]

    def close(self):
        self.connection.close()
