import logging
import os
import yaml
from livekit.agents import WorkerOptions, cli, JobContext, JobRequest
from livekit.agents.voice import AgentSession
from src.agents.rag import RagAgent
from src.agents.basic import BasicAgent

logger = logging.getLogger("voicya-dispatcher")

# Load config
CONFIG_PATH = os.path.join(os.path.dirname(__file__), "..", "config.yaml")
with open(CONFIG_PATH, "r") as f:
    APP_CONFIG = yaml.safe_load(f)

AGENTS_CONFIG = {a["id"]: a for a in APP_CONFIG["agents"]}

def prewarm(proc: JobRequest):
    proc.userdata["agent_config"] = AGENTS_CONFIG.get("basic-assistant") # Default prewarm

async def entrypoint(ctx: JobContext):
    logger.info(f"New job request. Metadata: {ctx.job.metadata}")
    
    # Extract agentId from metadata (passed from frontend)
    # Metadata format expected: JSON with agentId
    agent_id = "basic-assistant" # Default to basic assistant
    
    if ctx.job.metadata:
        try:
            import json
            metadata = json.loads(ctx.job.metadata)
            agent_id = metadata.get("agentId", "basic-assistant")
        except Exception as e:
            logger.error(f"Failed to parse metadata: {e}")

    agent_conf = AGENTS_CONFIG.get(agent_id)
    if not agent_conf:
        logger.warning(f"Agent ID '{agent_id}' not found. Falling back to basic-assistant.")
        agent_conf = AGENTS_CONFIG.get("basic-assistant", list(AGENTS_CONFIG.values())[0])

    logger.info(f"Dispatching agent: {agent_conf['name']} ({agent_conf['type']})")

    if agent_conf["type"] == "rag":
        agent = RagAgent(agent_conf)
    else:
        agent = BasicAgent(agent_conf)

    await ctx.connect()
    
    session = AgentSession()
    await session.start(agent=agent, room=ctx.room)

if __name__ == "__main__":
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint, prewarm_fnc=prewarm))
