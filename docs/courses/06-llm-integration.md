# Module 6: LLM Integration

Your agent harness is containerized and ready. Now connect it to an LLM—either a cloud API (OpenAI, Anthropic) or a local model running in its own container (Ollama).

## Option A: Cloud LLM APIs

This is the simplest path. Your agent container connects to Anthropic, OpenAI, or another cloud LLM API. You already learned how to pass API keys securely in Module 5.

Here's the Dockerfile again (same as Module 5, but explicit):

```dockerfile
FROM node:20-slim

WORKDIR /workspace

# Install Claude Code
RUN npm install -g @anthropic-ai/claude-code

# System dependencies
RUN apt-get update && apt-get install -y \
    git curl \
    && rm -rf /var/lib/apt/lists/*

VOLUME /workspace
CMD ["/bin/bash"]
```

### Running with Anthropic API

### Windows 11

=== "Podman"

    ```powershell
    # Set your API key
    $env:ANTHROPIC_API_KEY = "your-key"
    
    # Build
    podman build -t agent-harness .
    
    # Run with API key
    podman run -it \
      -e ANTHROPIC_API_KEY=$env:ANTHROPIC_API_KEY \
      -v C:\Users\YourName\projects:/workspace \
      agent-harness
    ```

=== "Docker"

    ```powershell
    # Set your API key
    $env:ANTHROPIC_API_KEY = "your-key"
    
    # Build
    docker build -t agent-harness .
    
    # Run with API key
    docker run -it \
      -e ANTHROPIC_API_KEY=$env:ANTHROPIC_API_KEY \
      -v C:\Users\YourName\projects:/workspace \
      agent-harness
    ```

### Linux & macOS

=== "Podman"

    ```bash
    # Set your API key
    export ANTHROPIC_API_KEY="your-key"
    
    # Build
    podman build -t agent-harness .
    
    # Run with API key
    podman run -it \
      -e ANTHROPIC_API_KEY=$ANTHROPIC_API_KEY \
      -v ~/projects:/workspace \
      agent-harness
    ```

=== "Docker"

    ```bash
    # Set your API key
    export ANTHROPIC_API_KEY="your-key"
    
    # Build
    docker build -t agent-harness .
    
    # Run with API key
    docker run -it \
      -e ANTHROPIC_API_KEY=$ANTHROPIC_API_KEY \
      -v ~/projects:/workspace \
      agent-harness
    ```

Inside the container, your agent has access to the Anthropic API. It works exactly like running locally, except it's isolated.

## Option B: Local LLM with Ollama

Instead of paying per token to a cloud API, run a local model in its own container. Ollama makes this simple. You get offline capability and can leverage GPU if you have one.

Here's a Docker Compose setup with two containers: your agent and Ollama:

```yaml
version: '3.8'

services:
  agent:
    build: .
    container_name: my-agent
    volumes:
      - ./workspace:/workspace
    environment:
      - OLLAMA_HOST=http://ollama:11434
    depends_on:
      - ollama
    stdin_open: true
    tty: true

  ollama:
    image: ollama/ollama:latest
    container_name: ollama
    ports:
      - "11434:11434"
    volumes:
      - ollama_data:/root/.ollama

volumes:
  ollama_data:
```

### Starting Both Containers

### Windows 11

=== "Podman"

    ```powershell
    # First time: start Ollama and pull a model
    podman-compose up -d ollama
    podman-compose exec ollama ollama pull mistral
    
    # Then start everything
    podman-compose up -d
    ```

=== "Docker"

    ```powershell
    # First time: start Ollama and pull a model
    docker-compose up -d ollama
    docker-compose exec ollama ollama pull mistral
    
    # Then start everything
    docker-compose up -d
    ```

### Linux & macOS

=== "Podman"

    ```bash
    # First time: start Ollama and pull a model
    podman-compose up -d ollama
    podman-compose exec ollama ollama pull mistral
    
    # Then start everything
    podman-compose up -d
    ```

=== "Docker"

    ```bash
    # First time: start Ollama and pull a model
    docker-compose up -d ollama
    docker-compose exec ollama ollama pull mistral
    
    # Then start everything
    docker-compose up -d
    ```

Now Ollama is running in one container, your agent is in another, and they can talk via the hostname `ollama:11434`.

**Common models to pull:**
- `mistral` - 7B, fast, good quality (recommended start)
- `llama2` - 7B-70B, depends on your GPU
- `neural-chat` - 7B, optimized for chat

### GPU Acceleration (Optional)

If you have an NVIDIA GPU, Ollama can use it. Just add `runtime: nvidia` to the Ollama service:

```yaml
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

First-time setup is slow (downloading a 4-7GB model). Subsequent runs are instant because the model is cached. With GPU, inference is 5-10x faster than CPU.

### Testing the Connection

Inside your agent container, verify Ollama is reachable:

```bash
curl http://ollama:11434/api/tags
```

You should see a JSON list of models you've pulled.

## Comparison: Cloud vs. Local

| Aspect | Cloud API | Local Ollama (CPU) | Local Ollama (GPU) |
|--------|-----------|------------------|-------------------|
| **Setup** | Set env var, run | Pull model (~10 min) | Pull model, enable GPU |
| **Speed** | Fast | Slow (tokens/second) | Fast (5-10x faster) |
| **Cost** | $$$ per token | Free | Free (electricity) |
| **Offline** | No (needs API) | Yes | Yes |
| **Hardware** | None | Any | NVIDIA GPU |

**Start here:** Cloud APIs are simplest. Switch to local Ollama if you want offline capability or predictable costs.

## What's Next?

You've completed all core modules! You can now:

- Containerize an agent harness
- Give it access to cloud LLMs or local models
- Keep your host system completely clean
- Share reproducible environments with your team

Next, explore the optional **Deep-Dives**:
- **Databases in Containers** - Persist agent results in PostgreSQL or MongoDB
- **VCS & Container Setup** - Git workflows for containerized projects
- **GUI in Containers** - Run graphical applications in containers (X11 forwarding, browser UIs)

---

**You did it.** From zero to containerized agent environments. You can scale this to any tool, language, or service. Containers are everywhere in modern software—you now understand how.
