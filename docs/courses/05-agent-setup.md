# Module 5: Agent Harness Setup

This is where it comes together. You'll containerize Claude Code or Open Code—putting the entire agent development environment in an isolated container.

## What We're Building

The goal: An agent harness (Claude Code or Open Code) running inside a container, with access to:
- Your project files (mounted as a volume)
- Development tools (git, curl, etc.)
- Network access to cloud LLMs (or local Ollama)
- Your API keys (passed securely via environment variables)

Your host system stays clean. The container is completely isolated. When you're done, stop the container and everything disappears.

## Claude Code in a Container

Here's a Dockerfile for Claude Code:

```dockerfile
FROM node:20-slim

WORKDIR /workspace

# Install Claude Code globally
RUN npm install -g @anthropic-ai/claude-code

# Install system dependencies
RUN apt-get update && apt-get install -y \
    git \
    curl \
    vim \
    && rm -rf /var/lib/apt/lists/*

# Workspace directory (mounted from your machine)
VOLUME /workspace

# Start a shell by default
CMD ["/bin/bash"]
```

This starts with Node.js, installs Claude Code, adds common tools, and exposes a workspace volume.

### Building and Running

### Windows 11

=== "Podman"

    ```powershell
    # Build the image
    podman build -t agent-harness .
    
    # Run it with your API key and workspace
    podman run -it --name my-agent `
      -e ANTHROPIC_API_KEY=$env:ANTHROPIC_API_KEY `
      -v C:\Users\YourName\projects:/workspace `
      agent-harness
    ```

=== "Docker"

    ```powershell
    # Build the image
    docker build -t agent-harness .
    
    # Run it with your API key and workspace
    docker run -it --name my-agent `
      -e ANTHROPIC_API_KEY=$env:ANTHROPIC_API_KEY `
      -v C:\Users\YourName\projects:/workspace `
      agent-harness
    ```

### Linux & macOS

=== "Podman"

    ```bash
    # Build the image
    podman build -t agent-harness .
    
    # Run it with your API key and workspace
    podman run -it --name my-agent \
      -e ANTHROPIC_API_KEY=$ANTHROPIC_API_KEY \
      -v ~/projects:/workspace \
      agent-harness
    ```

=== "Docker"

    ```bash
    # Build the image
    docker build -t agent-harness .
    
    # Run it with your API key and workspace
    docker run -it --name my-agent \
      -e ANTHROPIC_API_KEY=$ANTHROPIC_API_KEY \
      -v ~/projects:/workspace \
      agent-harness
    ```

You're now inside the container with Claude Code ready to go. Your `~/projects` folder on your machine is available as `/workspace` inside the container.

## Open Code in a Container

If you prefer Open Code, here's the Dockerfile:

```dockerfile
FROM python:3.12-slim

WORKDIR /workspace

# Install Open Code
RUN pip install open-code

# System dependencies
RUN apt-get update && apt-get install -y \
    git \
    curl \
    vim \
    && rm -rf /var/lib/apt/lists/*

# Workspace directory (mounted from your machine)
VOLUME /workspace

# Start a shell by default
CMD ["/bin/bash"]
```

The setup is identical—just Python instead of Node, and `pip` instead of `npm`. The rest works the same way.

## Handling API Keys Securely

Here's the critical part: **never hardcode API keys in Dockerfile or Compose files.**

Instead, pass them as environment variables at runtime:

### Windows 11

=== "Podman"

    ```powershell
    # Set the environment variable
    $env:ANTHROPIC_API_KEY = "your-actual-key"
    
    # Pass it to the container
    podman run -it -e ANTHROPIC_API_KEY=$env:ANTHROPIC_API_KEY agent-harness
    ```

=== "Docker"

    ```powershell
    # Set the environment variable
    $env:ANTHROPIC_API_KEY = "your-actual-key"
    
    # Pass it to the container
    docker run -it -e ANTHROPIC_API_KEY=$env:ANTHROPIC_API_KEY agent-harness
    ```

### Linux & macOS

=== "Podman"

    ```bash
    # Set the environment variable
    export ANTHROPIC_API_KEY="your-actual-key"
    
    # Pass it to the container
    podman run -it -e ANTHROPIC_API_KEY=$ANTHROPIC_API_KEY agent-harness
    ```

=== "Docker"

    ```bash
    # Set the environment variable
    export ANTHROPIC_API_KEY="your-actual-key"
    
    # Pass it to the container
    docker run -it -e ANTHROPIC_API_KEY=$ANTHROPIC_API_KEY agent-harness
    ```

The `-e ANTHROPIC_API_KEY=...` flag passes the environment variable into the container. The container has access to it, your API key never hits your `.gitignore`d files, and if you share the container, the key doesn't leak.

**Alternative: Use Compose with a `.env` file**

In Module 4 we used Compose. You can also use Compose here:

```yaml
version: '3.8'
services:
  agent:
    build: .
    volumes:
      - ./projects:/workspace
    environment:
      - ANTHROPIC_API_KEY=${ANTHROPIC_API_KEY}
    stdin_open: true
    tty: true
```

Then create a `.env` file (and add it to `.gitignore`):

```
ANTHROPIC_API_KEY=your-actual-key
```

When you run `podman-compose up`, it reads `.env` and passes the key to the container.

## What's Next?

In **Module 6: LLM Integration**, you'll connect this agent container to cloud LLM APIs or run a local model (Ollama) in a separate container.

---

**Remember:** API keys are secrets. Treat them like passwords. Never commit them to git. Pass them at runtime via environment variables.
