def mark_uncertain(answer: str, retrieved_knowledge: bool) -> str:
    if not retrieved_knowledge:
        return answer + "\n\nNote: I could not retrieve an approved knowledge source for this answer; please verify important facts."
    return answer
