"""Trusted factual Knowledge RAG collection."""
from ai_engine.vector_store import Stores
from ai_engine.embedding_service import Embedder

class KnowledgeRetriever:
    def __init__(self): self.stores=Stores(); self.embedder=Embedder()
    def search(self,query,k=5):
        vector=self.embedder.encode([query])[0]
        return self.stores.query(self.stores.knowledge,vector,k)
