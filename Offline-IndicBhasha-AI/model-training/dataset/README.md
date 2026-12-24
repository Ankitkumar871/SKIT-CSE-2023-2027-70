# Dataset formats

## Bhojpuri Language RAG (`bhojpuri_language.jsonl`)
One JSON object per line, for example:
```json
{"id":"bho-001","text":"रउआ केहू मदद चाहीं?","meaning_hi":"क्या आपको मदद चाहिए?","language":"bhojpuri","source":"native-speaker-reviewed","reviewed":true,"approved_for_rag":true,"license":"created-for-project"}
```
Only native-speaker-reviewed examples with `reviewed: true` and `approved_for_rag: true` are indexed. Use general Bhojpuri in Devanagari, not region-specific labeling.

## Knowledge RAG (`knowledge.jsonl`)
```json
{"id":"know-001","content":"Water boils at about 100°C at sea level under standard atmospheric pressure.","source":"source title and URL","license":"license or terms","approved_for_rag":true}
```
Verify factual accuracy and usage rights before approval. Keep source attribution.

Raw ASR transcripts remain under `raw/` and are never indexed automatically.
