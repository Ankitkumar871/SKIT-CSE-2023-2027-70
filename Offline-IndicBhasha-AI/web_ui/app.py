from flask import Flask, render_template, request, jsonify

from ai_engine.language.assistant import IndicBhashaAssistant
from ai_engine.language.voice_service import voice_service

app = Flask(__name__)

assistant = IndicBhashaAssistant()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/chat", methods=["POST"])
def chat():
    try:
        data = request.get_json(silent=True) or {}
        question = data.get("message", "").strip()

        if not question:
            return jsonify({"error": "Please enter a message."}), 400

        result = assistant.ask(question)

        return jsonify({
            "success": True,
            "answer": result["final_answer"],
            "language": result["detected_language"]
        })

    except Exception:
        app.logger.exception("Chat request failed")
        return jsonify({
            "error": "AI service is temporarily unavailable."
        }), 500


@app.route("/api/voice-input", methods=["POST"])
def voice_input():
    try:
        data = request.get_json(silent=True) or {}
        language = data.get("language", "en")

        if language not in ("en", "hi"):
            return jsonify({"error": "Unsupported language."}), 400

        recognized_text = voice_service.speech_to_text(
            language=language,
            duration=7
        )

        return jsonify({
            "success": True,
            "text": recognized_text
        })

    except Exception:
        app.logger.exception("Voice recognition failed")
        return jsonify({
            "error": "Voice recognition failed."
        }), 500


@app.route("/api/speak", methods=["POST"])
def speak():
    try:
        data = request.get_json(silent=True) or {}
        text = data.get("text", "").strip()
        language = data.get("language", "en")

        if not text:
            return jsonify({"error": "No text provided."}), 400

        if language not in ("en", "hi"):
            return jsonify({"error": "Unsupported language."}), 400

        voice_service.text_to_speech(text, language)

        return jsonify({"success": True})

    except Exception:
        app.logger.exception("Text-to-speech failed")
        return jsonify({
            "error": "Text-to-speech failed."
        }), 500


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)