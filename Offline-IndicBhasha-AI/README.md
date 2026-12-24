# Offline IndicBhasha AI

Hybrid multilingual assistant prototype: Qwen local model + separate Bhojpuri Language RAG + Knowledge RAG + system prompt. Gemini is an optional online fallback. The original SKIT chatbot repository is separate and must remain untouched.

## Setup (Python 3.12 recommended)
```bash
python3.12 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

## Download data (start small)
```bash
python model-training/scripts/download_bhojpuri.py --max-rows 100
python model-training/scripts/inspect_jsonl.py model-training/dataset/raw/bhojpuri/ai4bharat_bhojpuri.jsonl
```
Raw ASR data is unreviewed. It is NOT automatically added to either index. Review language labels, transcript quality, privacy and license first. Set `reviewed` and `approved_for_rag` true only after human review.

## Add approved records
- Bhojpuri language examples: `model-training/dataset/bhojpuri_language.jsonl`
- Trusted factual passages: `model-training/dataset/knowledge.jsonl`

Each JSONL line must be a JSON object. See `model-training/dataset/README.md`.

## Build indexes and chat
```bash
python -m ai_engine.build_indexes
python run_chat.py
```
The first run downloads the embedding model and selected Qwen model; check disk/RAM first. Defaults use a small Qwen model. CPU inference may be slow. For 4 GB Android deployment, quantization/runtime conversion and on-device benchmarks are a separate phase; this Python prototype is not an Android APK.
