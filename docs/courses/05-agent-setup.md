# Module 5: Agent Harness Setup

Run Claude Code or Open Code inside a containerized environment.

## Architecture

```
Your Host Machine
    ↓
┌─────────────────────────────┐
│  Agent Container            │
│  ├─ Claude Code / Open Code │
│  ├─ Project workspace       │
│  ├─ Development tools       │
│  └─ Network access (to LLMs)│
└─────────────────────────────┘
    ↓ (via API)
Cloud LLM or Local Ollama
```

## Setting Up Claude Code in a Container

### Dockerfile

```dockerfile
FROM node:20-slim

WORKDIR /workspace

# Install Claude Code
RUN npm install -g @anthropic-ai/claude-code

# Install system dependencies
RUN apt-get update && apt-get install -y \
    git \
    curl \
    vim \
    && rm -rf /var/lib/apt/lists/*

# Set up workspace
VOLUME /workspace
CMD ["/bin/bash"]
```

### Running

=== "Windows (PowerShell)"

    ```powershell
    docker build -t agent-harness .
    docker run -it --name my-agent \
      -e ANTHROPIC_API_KEY=$env:ANTHROPIC_API_KEY \
      -v C:\Users\YourName\projects:/workspace \
      agent-harness
    ```

=== "Linux & macOS (Bash)"

    ```bash
    docker build -t agent-harness .
    docker run -it --name my-agent \
      -e ANTHROPIC_API_KEY=$ANTHROPIC_API_KEY \
      -v ~/projects:/workspace \
      agent-harness
    ```

## Setting Up Open Code in a Container

Similar approach with Open Code instead:

```dockerfile
FROM python:3.11

WORKDIR /workspace

# Install Open Code
RUN pip install open-code

# System dependencies
RUN apt-get update && apt-get install -y \
    git \
    curl \
    && rm -rf /var/lib/apt/lists/*

VOLUME /workspace
CMD ["/bin/bash"]
```

## Environment Variables & Secrets

**Never hardcode API keys!** Use environment variables:

=== "Windows (PowerShell)"

    ```powershell
    $env:ANTHROPIC_API_KEY = "your-key-here"
    docker run -it -e ANTHROPIC_API_KEY=$env:ANTHROPIC_API_KEY agent-harness
    ```

=== "Linux & macOS (Bash)"

    ```bash
    export ANTHROPIC_API_KEY="your-key-here"
    docker run -it -e ANTHROPIC_API_KEY=$ANTHROPIC_API_KEY agent-harness
    ```

Or use a `.env` file with Compose.

## What's Next?

In **Module 6: LLM Integration**, you'll connect this container to cloud APIs or local Ollama.

---

**Security Note:** Keep API keys in environment variables or `.env` files (not in git).
