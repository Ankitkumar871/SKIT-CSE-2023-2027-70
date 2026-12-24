import json
from pathlib import Path

def read_jsonl(path):
    rows=[]
    p=Path(path)
    if not p.exists(): return rows
    with p.open(encoding="utf-8") as f:
        for line_no,line in enumerate(f,1):
            if not line.strip(): continue
            try: rows.append(json.loads(line))
            except json.JSONDecodeError as e: raise ValueError(f"{p}:{line_no}: {e}")
    return rows
