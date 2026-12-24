
from ai_engine.language.detector import detect_language
from ai_engine.language.nllb_translator import NLLBTranslator


class LanguagePipeline:
    """Offline English-Hindi language detection and translation."""

    def __init__(self):
        self.translator = None

    def _get_translator(self):
        if self.translator is None:
            self.translator = NLLBTranslator(max_length=128)
        return self.translator

    def prepare_input(self, text):
        """Detect input language and prepare English input for Qwen."""

        detection = detect_language(text)
        language = detection["language"]

        if language == "unknown":
            raise ValueError("Please enter English or Hindi text.")

        if language == "hi":
            english_text = self._get_translator().translate(
                text, "hi", "en"
            )
        else:
            english_text = text.strip()

        return {
            "original_language": language,
            "detected_language": language,
            "english_text": english_text,
            "confidence": detection["confidence"],
        }

    def restore_output(self, answer, original_language):
        """Convert Qwen's English answer into the user's language."""

        if not isinstance(answer, str) or not answer.strip():
            raise ValueError("Answer cannot be empty.")

        if original_language == "en":
            return answer.strip()

        if original_language == "hi":
            return self._get_translator().translate(
                answer.strip(), "en", "hi"
            )

        raise ValueError("Unsupported language.")
