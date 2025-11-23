import os
import logging
from sentence_transformers import SentenceTransformer
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct
import uuid

logger = logging.getLogger("voicya-qdrant")

class QdrantManager:
    def __init__(self, collection_name: str):
        self.collection_name = collection_name
        self.qdrant_url = os.getenv("QDRANT_URL", "http://qdrant:6333")
        self.client = QdrantClient(url=self.qdrant_url)
        self.embed_model = SentenceTransformer("all-MiniLM-L6-v2")
        self._ensure_collection()

    def _ensure_collection(self):
        try:
            self.client.get_collection(self.collection_name)
        except Exception:
            self.client.create_collection(
                collection_name=self.collection_name,
                vectors_config=VectorParams(size=384, distance=Distance.COSINE),
            )

    def index_documents(self, docs_dir: str):
        if not os.path.exists(docs_dir):
            logger.warning(f"Docs directory {docs_dir} does not exist.")
            return

        docs = []
        for fn in os.listdir(docs_dir):
            with open(os.path.join(docs_dir, fn), encoding="utf-8") as f:
                docs.append(f.read())

        if not docs:
            return

        count = self.client.count(self.collection_name).count
        if count == 0:
            logger.info(f"Indexing {len(docs)} documents into {self.collection_name}...")
            embs = self.embed_model.encode(docs, show_progress_bar=False)
            points = [
                PointStruct(id=str(uuid.uuid4()), vector=emb.tolist(), payload={"text": doc})
                for doc, emb in zip(docs, embs)
            ]
            self.client.upsert(collection_name=self.collection_name, points=points)
            logger.info("Indexing complete.")
        else:
            logger.info("Documents already indexed.")

    async def search(self, query: str, limit: int = 3) -> str:
        import asyncio
        loop = asyncio.get_running_loop()
        
        q_emb = await loop.run_in_executor(None, lambda: self.embed_model.encode([query]))
        
        search_result = await loop.run_in_executor(
            None, 
            lambda: self.client.search(
                collection_name=self.collection_name,
                query_vector=q_emb[0].tolist(),
                limit=limit
            )
        )

        if search_result:
            return "\n\n---\n\n".join(hit.payload["text"] for hit in search_result)
        return ""
