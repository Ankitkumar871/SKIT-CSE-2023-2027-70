import json,sys
from pathlib import Path
path=Path(sys.argv[1]) if len(sys.argv)>1 else Path("model-training/dataset/bhojpuri_language.jsonl")
errors=0; seen=set()
for n,line in enumerate(path.read_text(encoding="utf-8").splitlines(),1):
    if not line.strip(): continue
    try: row=json.loads(line)
    except Exception as e: print(f"Line {n}: invalid JSON: {e}"); errors+=1; continue
    text=row.get("text") or row.get("bhojpuri") or row.get("content")
    if not isinstance(text,str) or not text.strip(): print(f"Line {n}: missing text"); errors+=1
    key=(row.get("id"),text)
    if key in seen: print(f"Line {n}: duplicate record"); errors+=1
    seen.add(key)
print("Validation:","FAILED" if errors else "PASSED",f"({errors} issues)")
raise SystemExit(1 if errors else 0)
