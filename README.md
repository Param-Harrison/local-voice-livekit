# Voicya

Voicya is a local voice AI application designed for single-click CPU deployment. It uses Qdrant for local RAG support.

## Features
- **Local RAG**: Uses Qdrant for vector storage and retrieval.
- **CPU Optimized**: Designed to run on standard hardware.
- **Single Deployment**: Easy setup with Docker Compose.

## Quick Start

1.  Start the application:
    ```bash
    docker compose up --build
    ```
2.  Open [http://localhost:3000](http://localhost:3000).

## Architecture
- **Agent**: Python-based LiveKit agent.
- **Frontend**: Next.js application.
- **Qdrant**: Vector database for RAG.
- **Ollama**: Local LLM.
- **Whisper**: Speech-to-Text.
- **Kokoro**: Text-to-Speech.
