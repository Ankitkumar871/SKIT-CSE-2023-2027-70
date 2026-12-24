from .rag_pipeline import RAGPipeline
from .model_loader import LocalQwen

class Assistant:
    def __init__(self):
        self.rag=RAGPipeline()
        self.model=LocalQwen()
    def answer(self,question):
        prompt=self.rag.make_prompt(question)
        return self.model.generate(prompt)
