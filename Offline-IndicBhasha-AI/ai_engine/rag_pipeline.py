
from .embedding_service import Embedder
from .vector_store import Stores
from .language_detector import detect_language
from .prompt_builder import build_prompt


class RAGPipeline:

    def __init__(self):
        self.embedder = Embedder()
        self.stores = Stores()

    def make_prompt(self, question):
        if not isinstance(question, str) or not question.strip():
            raise ValueError("Question cannot be empty.")

        lang = detect_language(question)

        vector = self.embedder.encode([question])[0]

        language_examples = []

        if lang == "hi_or_bho":
            language_examples = self.stores.query(
                self.stores.language,
                vector,
                n=4
            )

        knowledge = self.stores.query(
            self.stores.knowledge,
            vector,
            n=4
        )

        prompt = build_prompt(
            question,
            lang,
            language_examples,
            knowledge
        )

        return prompt

    def close(self):
        self.stores.close()
