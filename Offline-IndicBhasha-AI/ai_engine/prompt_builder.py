def build_prompt(question, language, language_examples, knowledge):
    lang_block="\n".join(x["text"] for x in language_examples) or "No reviewed Bhojpuri language examples retrieved."
    knowledge_block="\n".join(x["text"] for x in knowledge) or "No trusted knowledge passages retrieved."
    return f"""You are Offline IndicBhasha AI, a careful multilingual assistant.
Answer in the language requested by the user. If the user writes Bhojpuri or explicitly requests Bhojpuri, respond in natural general Bhojpuri using Devanagari. Do not label Hindi as Bhojpuri. If unsure, say so.
Use language examples only to guide phrasing, not as factual evidence. Use knowledge passages as supporting context, but do not invent facts. If evidence is insufficient, clearly say that you cannot verify the answer.
Detected language hint: {language}
Bhojpuri language examples:
{lang_block}
Trusted knowledge context:
{knowledge_block}
User question: {question}
Answer:"""
