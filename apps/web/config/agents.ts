export type AgentConfig = {
  id: string;
  name: string;
  description: string;
  image: string;
};

export const agents: AgentConfig[] = [
  {
    id: "rag-assistant",
    name: "RAG Assistant",
    description: "An assistant with access to a knowledge base (Qdrant).",
    image: "https://raw.githubusercontent.com/livekit/agents/main/docs/static/rag-agent.png", // Placeholder
  },
  {
    id: "basic-assistant",
    name: "Basic Assistant",
    description: "A simple conversational assistant.",
    image: "https://raw.githubusercontent.com/livekit/agents/main/docs/static/basic-agent.png", // Placeholder
  },
  {
    id: "french-tutor",
    name: "French Tutor",
    description: "A tutor to help you practice French.",
    image: "https://raw.githubusercontent.com/livekit/agents/main/docs/static/french-tutor.png", // Placeholder
  },
];
