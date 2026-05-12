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

## Agent Harness with Elevated Privileges

By default, your agent container runs unprivileged (safest). But sometimes the agent needs to:
- Run Docker/Podman commands inside the container (Docker-in-Docker)
- Install system packages
- Access hardware or services
- Run administrative tasks

If your agent needs these capabilities, you have options.

### When You Need Privileged Agent

Common scenarios:

1. **Agent needs to manage containers** - You want the agent to build images, start services
2. **Agent needs system access** - Installing packages, configuring services
3. **Agent needs hardware access** - GPU, USB, special devices

### Option 1: Docker-in-Docker (Recommended)

Mount the host's Docker/Podman daemon into the container. The agent can manage containers without being fully privileged.

**Dockerfile:**

```dockerfile
FROM node:20-slim

WORKDIR /workspace

RUN npm install -g @anthropic-ai/claude-code

# Install system dependencies
RUN apt-get update && apt-get install -y \
    git \
    curl \
    docker.io \
    && rm -rf /var/lib/apt/lists/*

VOLUME /workspace
CMD ["/bin/bash"]
```

**Running with Docker access:**

### Windows 11

=== "Podman"

    ```powershell
    podman run -it --name my-agent `
      -e ANTHROPIC_API_KEY=$env:ANTHROPIC_API_KEY `
      -v C:\Users\YourName\projects:/workspace `
      -v /run/podman/podman.sock:/var/run/docker.sock `
      -e DOCKER_HOST=unix:///var/run/docker.sock `
      agent-harness
    ```

=== "Docker"

    ```powershell
    docker run -it --name my-agent `
      -e ANTHROPIC_API_KEY=$env:ANTHROPIC_API_KEY `
      -v C:\Users\YourName\projects:/workspace `
      -v /var/run/docker.sock:/var/run/docker.sock `
      agent-harness
    ```

### Linux & macOS

=== "Podman"

    ```bash
    podman run -it --name my-agent \
      -e ANTHROPIC_API_KEY=$ANTHROPIC_API_KEY \
      -v ~/projects:/workspace \
      -v /run/podman/podman.sock:/var/run/docker.sock \
      -e DOCKER_HOST=unix:///var/run/docker.sock \
      agent-harness
    ```

=== "Docker"

    ```bash
    docker run -it --name my-agent \
      -e ANTHROPIC_API_KEY=$ANTHROPIC_API_KEY \
      -v ~/projects:/workspace \
      -v /var/run/docker.sock:/var/run/docker.sock \
      agent-harness
    ```

Now inside the container, the agent can run Docker commands:

```bash
docker ps
docker build -t my-image .
docker run my-image
```

**Advantage:** Gives container access to Docker without full privilege escalation.  
**Caveat:** Mounting the socket is powerful—anyone inside can manage all containers on the host.

### Option 2: Privileged Agent (Use Sparingly)

If the agent needs more than Docker access, you can run it fully privileged. This is the "anything goes" approach.

**Same Dockerfile as above.**

**Running privileged:**

### Windows 11

=== "Podman"

    ```powershell
    podman run -it --name my-agent `
      -e ANTHROPIC_API_KEY=$env:ANTHROPIC_API_KEY `
      -v C:\Users\YourName\projects:/workspace `
      --privileged `
      agent-harness
    ```

=== "Docker"

    ```powershell
    docker run -it --name my-agent `
      -e ANTHROPIC_API_KEY=$env:ANTHROPIC_API_KEY `
      -v C:\Users\YourName\projects:/workspace `
      --privileged `
      agent-harness
    ```

### Linux & macOS

=== "Podman"

    ```bash
    podman run -it --name my-agent \
      -e ANTHROPIC_API_KEY=$ANTHROPIC_API_KEY \
      -v ~/projects:/workspace \
      --privileged \
      agent-harness
    ```

=== "Docker"

    ```bash
    docker run -it --name my-agent \
      -e ANTHROPIC_API_KEY=$ANTHROPIC_API_KEY \
      -v ~/projects:/workspace \
      --privileged \
      agent-harness
    ```

Now the agent has full system access. It can install packages, run services, manage hardware—anything.

**Advantage:** Maximum flexibility. The agent can do anything.  
**Disadvantage:** Loses container isolation. Security risk if the agent is compromised.

### Option 3: Compose with Privileges

Using Docker Compose, add `privileged: true` or mount the socket:

```yaml
version: '3.8'

services:
  agent:
    build: .
    container_name: my-agent
    volumes:
      - ./projects:/workspace
      - /var/run/docker.sock:/var/run/docker.sock  # Docker access
    environment:
      - ANTHROPIC_API_KEY=${ANTHROPIC_API_KEY}
      - DOCKER_HOST=unix:///var/run/docker.sock
    stdin_open: true
    tty: true
```

Or for full privilege:

```yaml
services:
  agent:
    build: .
    privileged: true  # Full privilege
    volumes:
      - ./projects:/workspace
```

### When to Use Each

| Option | Use When | Security |
|--------|----------|----------|
| **Unprivileged (default)** | Agent doesn't need system access | Best |
| **Docker-in-Docker** | Agent needs to manage containers | Good |
| **Fully Privileged** | Agent needs full system access | Use sparingly |

**Recommendation:** Start with unprivileged. If the agent hits a permission error, add Docker-in-Docker. Only go fully privileged as a last resort.

### Security Note

Giving the agent elevated privileges is powerful. If someone compromises your agent (malicious LLM output, injection attack, etc.), they have access to everything you granted.

- **Docker-in-Docker:** They can manage your containers. Significant, but scoped.
- **Privileged:** They have root access to your machine. Very dangerous.

Always prefer the minimum privilege needed.

## What's Next?

In **Module 6: LLM Integration**, you'll connect this agent container to cloud LLM APIs or run a local model (Ollama) in a separate container.

---

**Remember:** API keys are secrets. Treat them like passwords. Never commit them to git. Pass them at runtime via environment variables.
