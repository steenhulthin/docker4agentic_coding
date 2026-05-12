---
layout: course
title: "Module 1: Getting Started"
description: "Install Docker or Podman and understand containerization basics"
module: 1
---

## What is Containerization?

Containerization is a lightweight form of virtualization that packages your application and all its dependencies into a single unit called a **container**. Unlike virtual machines, containers share the host OS kernel, making them fast and efficient.

### Key Concepts

- **Image**: A blueprint for creating containers (like a class in programming)
- **Container**: A running instance of an image (like an object instantiated from a class)
- **Registry**: A repository where images are stored and shared
- **Volume**: Persistent storage that outlives container instances

## Why Docker or Podman?

Both Docker and Podman let you create isolated environments without cluttering your system:

| Aspect | Docker | Podman |
|--------|--------|--------|
| **Architecture** | Daemon-based (background service) | Daemon-less |
| **Root Privilege** | Requires Docker daemon to run as root | Can run rootless |
| **Compatibility** | Industry standard | Docker-compatible |
| **Learning Curve** | Slightly gentler | Nearly identical |

**Choose Docker** if you're learning containerization or working on a team that uses Docker.  
**Choose Podman** if you prefer daemon-less operation or rootless containers.

## Installation

### Docker

**Ubuntu/Debian:**
```bash
sudo apt-get update
sudo apt-get install docker.io docker-compose
sudo usermod -aG docker $USER
newgrp docker
```

**macOS (with Homebrew):**
```bash
brew install docker docker-compose
# Use Docker Desktop or colima: brew install colima
colima start
```

**Verify Installation:**
```bash
docker --version
docker run hello-world
```

### Podman

**Ubuntu/Debian:**
```bash
sudo apt-get install podman podman-compose
```

**macOS (with Homebrew):**
```bash
brew install podman podman-compose
podman machine init
podman machine start
```

**Verify Installation:**
```bash
podman --version
podman run hello-world
```

## Your First Container

### With Docker

```bash
docker run -it ubuntu:22.04 bash
```

This command:
- `run` - starts a new container
- `-it` - interactive terminal mode
- `ubuntu:22.04` - the image to use
- `bash` - the command to run inside the container

### With Podman

```bash
podman run -it ubuntu:22.04 bash
```

The syntax is identical! You can usually substitute `podman` for `docker` in any command.

## Container Lifecycle

```
Create → Start → Run → Stop → Remove
```

Common commands (works with both Docker and Podman):

```bash
# Create and run a container
container run -d --name my-app ubuntu sleep 1000

# List running containers
container ps

# List all containers (including stopped)
container ps -a

# Execute a command in a running container
container exec -it my-app bash

# Stop a container
container stop my-app

# Remove a container
container rm my-app
```

> **Tip:** Replace `docker` or `podman` with just `container` above, then add `--driver` flag if needed.

## What's Next?

In **Module 2: Docker Basics**, you'll learn:
- How to build custom images with Dockerfiles
- Understanding layers and image efficiency
- Managing images and containers effectively

---

**Practice Exercises:**

1. Install Docker or Podman
2. Run `hello-world` to verify installation
3. Start an interactive Ubuntu container
4. Inside the container, install a package: `apt-get install -y curl`
5. Test it: `curl https://example.com`
6. Exit and remove the container

This hands-on practice confirms your installation works!
