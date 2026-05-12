# Module 2: Docker/Podman Fundamentals

Understand images, layers, registries, and how containerization really works.

## Images: The Building Blocks

An **image** is a read-only template for creating containers. Think of it as:
- A snapshot of an entire file system
- Packaged with all dependencies
- Immutable (doesn't change once built)

### Image Layers

Images are built in **layers**, each representing a step:

```dockerfile
FROM ubuntu:22.04          # Layer 1: Base OS
RUN apt-get update         # Layer 2: Update packages
RUN apt-get install curl   # Layer 3: Install curl
COPY app.py /app/          # Layer 4: Copy application
CMD ["python", "app.py"]   # Layer 5: Default command
```

Each layer is cached, so rebuilding only recalculates changed layers.

## Registries: Where Images Live

A **registry** is a repository of images. Docker Hub is the default:

=== "Windows (PowerShell)"

    ```powershell
    # Search for an image
    docker search ubuntu
    
    # Pull an image (download)
    docker pull python:3.11-slim
    
    # List local images
    docker images
    ```

=== "Linux & macOS (Bash)"

    ```bash
    # Search for an image
    docker search ubuntu
    
    # Pull an image (download)
    docker pull python:3.11-slim
    
    # List local images
    docker images
    ```

### Image Tags

Tags identify specific versions:

```
python:3.11-slim  ← Image name : tag
```

- `latest` - Most recent version (default if not specified)
- `3.11-slim` - Specific version (recommended)
- `3.11` - Minor version (updates automatically)

## Running Containers from Images

Every `docker run` command:

1. Checks if image exists locally
2. If not, pulls from registry
3. Creates a new container
4. Runs the specified command

=== "Windows (PowerShell)"

    ```powershell
    # Run a command, then exit
    docker run python:3.11 python -c "print('Hello')"
    
    # Run interactively
    docker run -it ubuntu:22.04 bash
    
    # Run in background
    docker run -d --name web-server nginx
    ```

=== "Linux & macOS (Bash)"

    ```bash
    # Run a command, then exit
    docker run python:3.11 python -c "print('Hello')"
    
    # Run interactively
    docker run -it ubuntu:22.04 bash
    
    # Run in background
    docker run -d --name web-server nginx
    ```

## Essential Flags

| Flag | Meaning |
|------|---------|
| `-it` | Interactive terminal (stdin + tty) |
| `-d` | Detach (run in background) |
| `--name` | Give the container a name |
| `-p 8000:8000` | Port mapping (host:container) |
| `-e VAR=value` | Environment variable |
| `-v /host:/container` | Volume/mount |

## What's Next?

In **Module 3: Containerizing Applications**, you'll learn:
- How to write a Dockerfile
- Best practices for building efficient images
- Building and running your own containers

---

**Note:** This module is a foundation for upcoming modules. Master the concepts here before moving on.
