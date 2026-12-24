import json
import os
import queue

import sounddevice as sd
import pyttsx3
from vosk import Model, KaldiRecognizer


BASE_DIR = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..", "..")
)

MODEL_PATHS = {
    "en": os.path.join(
        BASE_DIR, "models", "vosk",
        "vosk-model-small-en-us-0.15"
    ),
    "hi": os.path.join(
        BASE_DIR, "models", "vosk",
        "vosk-model-small-hi-0.22"
    )
}


class VoiceService:

    def __init__(self):
        self.models = {}

    def load_model(self, language):
        if language not in MODEL_PATHS:
            raise ValueError("Only English and Hindi are supported.")

        if language not in self.models:
            path = MODEL_PATHS[language]

            if not os.path.isdir(path):
                raise FileNotFoundError(
                    f"Vosk model not found: {path}"
                )

            print(f"Loading {language} voice model...")
            self.models[language] = Model(path)

        return self.models[language]

    def speech_to_text(self, language="en", duration=7):
        model = self.load_model(language)
        audio_queue = queue.Queue()
        recognizer = KaldiRecognizer(model, 16000)

        def audio_callback(indata, frames, time, status):
            if status:
                print(status)
            audio_queue.put(bytes(indata))

        print("Speak now...")

        with sd.RawInputStream(
            samplerate=16000,
            blocksize=8000,
            dtype="int16",
            channels=1,
            callback=audio_callback
        ):
            for _ in range(int(duration * 16000 / 8000)):
                data = audio_queue.get()
                recognizer.AcceptWaveform(data)

        result = json.loads(recognizer.FinalResult())
        return result.get("text", "").strip()

    def text_to_speech(self, text, language="en"):
        engine = pyttsx3.init()
        engine.say(text)
        engine.runAndWait()
        engine.stop()


voice_service = VoiceService()