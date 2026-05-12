# Module 6: LLM Integration

Connect your agent harness to cloud LLMs (OpenAI, Anthropic) or local models (Ollama with GPU support).

## Cloud LLM Integration

### OpenAI API Setup

```dockerfile
FROM node:20-slim

WORKDIR /workspace

RUN npm install -g @anthropic-ai/claude-code openai

# Install dependencies
RUN apt-get update && apt-get install -y \
    git curl python3 python3-pip \
    && rm -rf /var/lib/apt/lists/*

VOLUME /workspace
ENV ANTHROPIC_API_KEY=""
CMD ["/bin/bash"]
```

### Running with API Key

=== "Windows (PowerShell)"

    ```powershell
    docker run -it \
      -e ANTHROPIC_API_KEY=$env:ANTHROPIC_API_KEY \
      -v C:\workspace:/workspace \
      my-agent-harness
    ```

=== "Linux & macOS (Bash)"

    ```bash
    docker run -it \
      -e ANTHROPIC_API_KEY=$ANTHROPIC_API_KEY \
      -v ~/workspace:/workspace \
      my-agent-harness
    ```

## Local LLM with Ollama (+ Optional GPU)

### Docker Compose Setup

```yaml
version: '3'

services:
  agent:
    build: .
    container_name: my-agent
    volumes:
      - ./workspace:/workspace
    environment:
      - LOCAL_LLM_URL=http://ollama:11434
    depends_on:
      - ollama
    stdin_open: true
    tty: true
    command: /bin/bash

  ollama:
    image: ollama/ollama:latest
    container_name: ollama-server
    ports:
      - "11434:11434"
    volumes:
      - ollama_data:/root/.ollama
    environment:
      - OLLAMA_HOST=0.0.0.0:11434

volumes:
  ollama_data:
```

### With NVIDIA GPU Support

```yaml
version: '3'

services:
  ollama:
    image: ollama/ollama:latest
    runtime: nvidia
    environment:
      - NVIDIA_VISIBLE_DEVICES=all
      - OLLAMA_HOST=0.0.0.0:11434
    volumes:
      - ollama_data:/root/.ollama
    ports:
      - "11434:11434"
```

### Starting Ollama

=== "First Time"

    ```bash
    docker-compose up -d ollama
    
    # Pull a model (takes a few minutes)
    docker-compose exec ollama ollama pull mistral
    # or
    docker-compose exec ollama ollama pull llama2
    ```

=== "Running Containers"

    ```bash
    docker-compose up -d
    
    # Test local LLM connection
    docker-compose exec agent \
      curl http://ollama:11434/api/generate \
      -d '{"model":"mistral","prompt":"Hello"}'
    ```

## GPU Performance Notes

| Setup | Speed | GPU Memory | Cost |
|-------|-------|-----------|------|
| Cloud API | Fast | N/A | $$$ (per token) |
| Local Ollama (CPU) | Slow | N/A | Free |
| Local Ollama (GPU) | Very Fast | 4-12 GB | Free |

**Recommendation:** 
- Start with cloud APIs (easiest)
- Switch to local Ollama if you want offline capability
- Add GPU if you're running models frequently

## What's Next?

You've completed all core modules! Optional deep-dives:
- **Databases in Containers** - Store agent results persistently
- **VCS & Container Setup** - Git workflows for reproducible environments

---

**Congratulations!** You can now containerize AI agent environments with optional GPU support.
