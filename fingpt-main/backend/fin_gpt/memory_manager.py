# backend/fin_gpt/memory_manager.py
from backend.fin_gpt.embeddings.vector_store_faiss import VectorStoreFAISS


class MemoryManager:
    """
    High-level interface for memory operations:
    - Add data to memory
    - Retrieve relevant context
    """

    def __init__(self):
        self.vector_store = VectorStoreFAISS()

    def store(self, key: str, text: str, meta=None):
        """Store text and metadata in memory."""
        return self.vector_store.add(key, text, meta or {})

    def recall(self, query: str, top_k: int = 3):
        """Retrieve the most relevant memory items."""
        return self.vector_store.search(query, top_k=top_k)
