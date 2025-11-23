import logging
import os
from .base import BaseAgent
from ..core.qdrant_manager import QdrantManager
from livekit.agents import ChatContext, ChatMessage

logger = logging.getLogger("voicya-rag-agent")

class RagAgent(BaseAgent):
    def __init__(self, config: dict):
        super().__init__(config)
        self.qdrant = QdrantManager(config.get("knowledge_base", "voicya_docs"))
        
        # Index docs on startup (could be moved to a separate job)
        docs_dir = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "docs")
        self.qdrant.index_documents(docs_dir)

    async def on_user_turn_completed(self, turn_ctx: ChatContext, new_message: ChatMessage) -> None:
        rag_content = await self.qdrant.search(new_message.text_content)
        if rag_content:
            turn_ctx.add_message(
                role="user",
                content=f"Additional information relevant to the user's next message: {rag_content}"
            )
            logger.info(f"Added RAG content to chat context.")
