
from ai_engine.language.pipeline import LanguagePipeline
from ai_engine.language.qwen_service import QwenService


class IndicBhashaAssistant:
    """Offline English-Hindi AI assistant using local Qwen."""

    def __init__(self):
        self.language_pipeline = LanguagePipeline()
        self.qwen = QwenService()

    def ask(self, question):
        if not isinstance(question, str) or not question.strip():
            raise ValueError("Please enter a question.")

        # Step 1: Detect language and prepare English input
        prepared = self.language_pipeline.prepare_input(question)

        # Step 2: Generate an answer using local Qwen
        english_answer = self.qwen.generate_answer(
            prepared["english_text"]
        )

        # Step 3: Convert answer into the user's original language
        final_answer = self.language_pipeline.restore_output(
            english_answer,
            prepared["original_language"]
        )

        return {
            "question": question,
            "detected_language": prepared["detected_language"],
            "english_question": prepared["english_text"],
            "english_answer": english_answer,
            "final_answer": final_answer,
        }


if __name__ == "__main__":
    assistant = IndicBhashaAssistant()

    print("Offline IndicBhasha AI Assistant")
    print("Supported languages: English and Hindi")
    print("Type 'exit' to quit.\n")

    while True:
        question = input("You: ").strip()

        if question.lower() in ("exit", "quit"):
            print("Assistant: Goodbye!")
            break

        try:
            result = assistant.ask(question)
            print("\nDetected language:", result["detected_language"])
            print("Assistant:", result["final_answer"], "\n")

        except Exception as error:
            print("Error:", error, "\n")