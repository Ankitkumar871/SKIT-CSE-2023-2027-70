from pathlib import Path
import gc

import numpy as np
import onnxruntime as ort
from tokenizers import Tokenizer


class NLLBTranslator:
    """Memory-conscious offline NLLB translation using ONNX Runtime."""

    LANGUAGE_CODES = {
        "en": "eng_Latn",
        "hi": "hin_Deva",
    }

    def __init__(self, model_dir=None, max_length=64):
        root = Path(__file__).resolve().parents[2]

        self.model_dir = Path(
            model_dir or root / "models" / "translation" / "nllb-200"
        )
        onnx_dir = self.model_dir / "onnx"

        self.encoder_path = onnx_dir / "encoder_model_quantized.onnx"
        self.decoder_path = onnx_dir / "decoder_model_quantized.onnx"
        self.cached_decoder_path = (
            onnx_dir / "decoder_with_past_model_quantized.onnx"
        )

        required = [
            self.encoder_path,
            self.decoder_path,
            self.cached_decoder_path,
            self.model_dir / "tokenizer.json",
        ]

        for path in required:
            if not path.is_file():
                raise FileNotFoundError(f"Missing model file: {path}")

        self.max_length = max_length
        self.eos_token_id = 2
        self.decoder_start_token_id = 2

        print("Loading tokenizer...")
        self.tokenizer = Tokenizer.from_file(
            str(self.model_dir / "tokenizer.json")
        )

        self.language_ids = {}

        for language, code in self.LANGUAGE_CODES.items():
            token_id = self.tokenizer.token_to_id(code)
            if token_id is None:
                raise ValueError(f"Missing language token: {code}")
            self.language_ids[language] = token_id

        print("Translator initialized. ONNX models will load on demand.")

    @staticmethod
    def _load_session(model_path):
        options = ort.SessionOptions()
        options.intra_op_num_threads = 2
        options.inter_op_num_threads = 1
        options.execution_mode = ort.ExecutionMode.ORT_SEQUENTIAL
        options.graph_optimization_level = (
            ort.GraphOptimizationLevel.ORT_ENABLE_BASIC
        )
        options.enable_cpu_mem_arena = False
        options.enable_mem_pattern = False

        return ort.InferenceSession(
            str(model_path),
            sess_options=options,
            providers=["CPUExecutionProvider"],
        )

    def _encode(self, text, source_language):
        if source_language not in self.language_ids:
            raise ValueError("Unsupported source language.")

        ids = self.tokenizer.encode(text).ids.copy()

        if not ids:
            raise ValueError("Input produced no tokens.")

        ids[0] = self.language_ids[source_language]
        return np.asarray([ids], dtype=np.int64)

    def _run_encoder(self, input_ids, attention_mask):
        print("Loading encoder...")
        session = self._load_session(self.encoder_path)

        try:
            outputs = session.run(
                None,
                {
                    "input_ids": input_ids,
                    "attention_mask": attention_mask,
                },
            )
            encoder_hidden = outputs[0]
        finally:
            del session
            gc.collect()

        print("Encoder unloaded.")
        return encoder_hidden

    def _create_initial_cache(self, encoder_hidden, attention_mask):
        print("Loading initial decoder...")
        session = self._load_session(self.decoder_path)

        try:
            decoder_input = np.asarray(
                [[self.decoder_start_token_id]], dtype=np.int64
            )

            outputs = session.run(
                None,
                {
                    "input_ids": decoder_input,
                    "encoder_hidden_states": encoder_hidden,
                    "encoder_attention_mask": attention_mask,
                },
            )

            output_names = [
                item.name for item in session.get_outputs()
            ]

            cache = {}

            for name, value in zip(output_names, outputs):
                if name.startswith("present."):
                    past_name = name.replace(
                        "present.", "past_key_values.", 1
                    )
                    cache[past_name] = value

            if len(cache) != 48:
                raise RuntimeError(
                    f"Expected 48 cache tensors, got {len(cache)}"
                )

        finally:
            del session
            gc.collect()

        del encoder_hidden
        gc.collect()

        print("Initial decoder unloaded.")
        return cache

    def _generate(self, attention_mask, cache, target_language):
        print("Loading cached decoder...")
        session = self._load_session(self.cached_decoder_path)

        try:
            expected = {
                item.name
                for item in session.get_inputs()
                if item.name.startswith("past_key_values.")
            }

            if set(cache) != expected:
                raise RuntimeError("Decoder cache mapping mismatch.")

            target_token = self.language_ids[target_language]
            next_token = target_token
            generated = []

            output_names = [
                item.name for item in session.get_outputs()
            ]

            for _ in range(self.max_length):
                if next_token == self.eos_token_id:
                    break

                generated.append(next_token)

                feeds = {
                    "input_ids": np.asarray(
                        [[next_token]], dtype=np.int64
                    ),
                    "encoder_attention_mask": attention_mask,
                    **cache,
                }

                outputs = session.run(None, feeds)
                logits = outputs[0]
                next_token = int(np.argmax(logits[0, -1, :]))

                for name, value in zip(output_names[1:], outputs[1:]):
                    past_name = name.replace(
                        "present.", "past_key_values.", 1
                    )
                    cache[past_name] = value

            result = self.tokenizer.decode(generated)

        finally:
            del session
            gc.collect()

        print("Cached decoder unloaded.")
        return result

    def translate(self, text, source_language, target_language):
        if not isinstance(text, str) or not text.strip():
            raise ValueError("Input text cannot be empty.")

        if source_language not in self.LANGUAGE_CODES:
            raise ValueError("Unsupported source language.")

        if target_language not in self.LANGUAGE_CODES:
            raise ValueError("Unsupported target language.")

        if source_language == target_language:
            return text.strip()

        input_ids = self._encode(text.strip(), source_language)
        attention_mask = np.ones_like(input_ids, dtype=np.int64)

        encoder_hidden = self._run_encoder(
            input_ids, attention_mask
        )

        cache = self._create_initial_cache(
            encoder_hidden, attention_mask
        )

        del encoder_hidden
        gc.collect()

        result = self._generate(
            attention_mask, cache, target_language
        )

        del cache
        gc.collect()

        return result
