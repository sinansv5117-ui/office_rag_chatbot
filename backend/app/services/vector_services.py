import os
import chromadb
from chromadb.utils import embedding_functions
from app.config.setting import settings
from typing import List

class VectorDBService:
    def __init__(self):
        self.client = chromadb.PersistentClient(path=settings.CHROMA_PERSIST_DIR)
        
        # FIX: Switched from OpenAI to local ONNX MiniLM engine (100% free, no api key required)
        self.embedding_fn = embedding_functions.DefaultEmbeddingFunction()
        
        self.collection = self.client.get_or_create_collection(
            name=settings.CHROMA_COLLECTION_NAME,
            embedding_function=self.embedding_fn,
            metadata={"hnsw:space": settings.VECTOR_DISTANCE_METRIC}
        )

    def sliding_window_chunker(self, text: str) -> List[str]:
        if settings.CHUNK_OVERLAP >= settings.CHUNK_SIZE:
            raise ValueError("CHUNK_OVERLAP must be smaller than CHUNK_SIZE.")

        words = text.split()
        chunks = []
        i = 0
        while i < len(words):
            chunk_slice = words[i:i + settings.CHUNK_SIZE]
            chunks.append(" ".join(chunk_slice))
            i += settings.CHUNK_SIZE - settings.CHUNK_OVERLAP
        return chunks

    def seed_knowledge_base(self):
        if self.collection.count() == 0 and os.path.exists(settings.DEFAULT_DATA_SOURCE):
            print(f"[VECTOR CORE] Initializing raw asset migration from: {settings.DEFAULT_DATA_SOURCE}")
            with open(settings.DEFAULT_DATA_SOURCE, "r", encoding="utf-8") as file:
                raw_data = file.read()
                
            chunks = self.sliding_window_chunker(raw_data)
            ids = [f"node_id_{idx}" for idx in range(len(chunks))]
            metadatas = [{"origin": "nexustech_office_directory.txt"} for _ in chunks]
            
            self.collection.add(documents=chunks, ids=ids, metadatas=metadatas)
            print(f"[VECTOR CORE] Injection processing complete. {len(chunks)} nodes indexed.")

    def query_nearest_neighbors(self, query_text: str, max_results: int = 3) -> List[str]:
        results = self.collection.query(
            query_texts=[query_text],
            n_results=max_results
        )
        documents = results.get('documents', [[]])
        return documents[0] if documents else []

vector_service = VectorDBService()
