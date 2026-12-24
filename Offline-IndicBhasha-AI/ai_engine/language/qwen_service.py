
import requests


class QwenService:
    """Generate English answers using local Qwen through Ollama."""

    def __init__(self, model="qwen3:0.6b"):
        self.model = model
        self.api_url = "http://localhost:11434/api/generate"

    def generate_answer(self, prompt):
        if not isinstance(prompt, str) or not prompt.strip():
            raise ValueError("Prompt cannot be empty.")

        payload = {
            "model": self.model,
            "prompt": (
                "Answer in English only. "
                "Give a clear and helpful response.\n\n"
                f"Question: {prompt.strip()}"
            ),
            "stream": False,
            "think": False,
        }

        try:
            response = requests.post(
                self.api_url,
                json=payload,
                timeout=180,
            )
            response.raise_for_status()

        except requests.exceptions.ConnectionError:
            raise RuntimeError(
                "Ollama is not running. Start Ollama and try again."
            )

        except requests.exceptions.Timeout:
            raise RuntimeError("Qwen response timed out.")

        data = response.json()
        answer = data.get("response", "").strip()

        if not answer:
            raise RuntimeError("Qwen returned an empty answer.")

        return answer
