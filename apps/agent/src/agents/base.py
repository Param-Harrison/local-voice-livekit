import logging
from livekit.agents.voice import Agent
from livekit.plugins import openai, silero, groq
from livekit.agents import ChatContext, ChatMessage

logger = logging.getLogger("voicya-agent")

class BaseAgent(Agent):
    def __init__(self, config: dict):
        self.config = config
        
        stt = openai.STT(base_url="http://whisper:80/v1", model="Systran/faster-whisper-small")
        llm = openai.LLM(base_url="http://ollama:11434/v1", model="gemma3:4b", timeout=30)
        tts = groq.TTS(base_url="http://kokoro:8880/v1", model="kokoro", voice="af_nova")
        vad_inst = silero.VAD.load()
        
        super().__init__(
            instructions=config.get("system_prompt", "You are a helpful assistant."),
            stt=stt,
            llm=llm,
            tts=tts,
            vad=vad_inst
        )
        
        self._setup_metrics(stt, llm, tts, vad_inst)

    def _setup_metrics(self, stt, llm, tts, vad):
        # Simplified metrics setup for brevity, can be expanded as needed
        pass

    async def on_user_turn_completed(self, turn_ctx: ChatContext, new_message: ChatMessage) -> None:
        # Default implementation does nothing extra
        pass
