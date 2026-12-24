import json,sys
from collections import Counter
path=sys.argv[1] if len(sys.argv)>1 else "model-training/dataset/raw/bhojpuri/ai4bharat_bhojpuri.jsonl"
langs=Counter(); total=0
with open(path,encoding="utf-8") as f:
    for line_no,line in enumerate(f,1):
        if not line.strip(): continue
        row=json.loads(line); total+=1; langs[row.get("language","unknown")]+=1
        if total<=5: print(f"[{line_no}]",row.get("language"),row.get("text",""))
print("Total records:",total); print("Language labels:",dict(langs))
