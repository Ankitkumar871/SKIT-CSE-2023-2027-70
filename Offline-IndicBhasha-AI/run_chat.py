from ai_engine.orchestrator import Assistant

def main():
    assistant = Assistant()
    print("Offline IndicBhasha AI — type 'exit' to stop")
    while True:
        question = input("\nYou: ").strip()
        if question.lower() in {"exit", "quit"}: break
        if not question: continue
        try: print("\nAssistant:", assistant.answer(question))
        except Exception as exc: print("Error:", exc)

if __name__ == "__main__": main()
