# Module 1: Getting Started

Install Docker or Podman and understand containerization fundamentals.

## What Is Containerization?

A **container** is a lightweight, isolated package containing:
- Your application code
- All dependencies (libraries, runtime)
- Configuration

Unlike virtual machines, containers share the host OS kernel, making them fast and efficient.

**Key Analogy:** If a VM is like renting an apartment with its own building, a container is like renting a single room that shares utilities (the kernel) with others.

## Docker vs. Podman

Both achieve the same goal with different approaches:

| Feature | Docker | Podman |
|---------|--------|--------|
| Architecture | Daemon-based (background service) | Daemon-less |
| Root Privilege | Daemon runs as root | Can run rootless |
| Compatibility | Industry standard | Docker-compatible |
| Command Syntax | Same commands as Podman | Same commands as Docker |

**For this course:** Commands work identically with both. Choose one and go. Podman is slightly more modern; Docker is more industry-standard.

## Installation

### Windows 11

=== "Docker"

    **Option 1: Docker Desktop (Recommended)**
    
    1. Download [Docker Desktop for Windows](https://www.docker.com/products/docker-desktop)
    2. Run the installer and follow prompts
    3. Restart your computer
    4. Open PowerShell and verify:
    ```powershell
    docker --version
    docker run hello-world
    ```
    
    **Option 2: Podman (Daemon-less)**
    
    Use WSL2 or Hyper-V. See Podman section below.

=== "Podman"

    **Install on Windows 11**
    
    1. Download [Podman for Windows](https://podman.io/docs/installation#windows)
    2. Run installer and follow prompts
    3. Open PowerShell and verify:
    ```powershell
    podman --version
    podman run hello-world
    ```

### Linux (Ubuntu/Debian)

=== "Docker"

    ```bash
    # Update package manager
    sudo apt-get update
    
    # Install Docker
    sudo apt-get install -y docker.io docker-compose
    
    # Add your user to docker group (non-privileged)
    sudo usermod -aG docker $USER
    newgrp docker
    
    # Verify
    docker --version
    docker run hello-world
    ```

=== "Podman"

    ```bash
    # Install Podman
    sudo apt-get install -y podman podman-compose
    
    # Enable rootless mode (optional, but recommended)
    podman system migrate
    
    # Verify
    podman --version
    podman run hello-world
    ```

### macOS

=== "Docker"

    **With Homebrew (Recommended)**
    
    ```bash
    # Install Docker (includes Docker Compose)
    brew install docker
    
    # Start Docker daemon (use Colima, the open-source Docker runtime for Mac)
    brew install colima
    colima start
    
    # Verify
    docker --version
    docker run hello-world
    ```
    
    **Alternative: Docker Desktop**
    
    Download from [Docker Desktop for Mac](https://www.docker.com/products/docker-desktop) instead of Homebrew.

=== "Podman"

    ```bash
    # Install Podman
    brew install podman
    
    # Initialize and start Podman machine
    podman machine init
    podman machine start
    
    # Verify
    podman --version
    podman run hello-world
    ```

## Your First Container

Run an interactive Ubuntu container:

=== "Windows (PowerShell)"

    ```powershell
    docker run -it ubuntu:22.04 bash
    ```

=== "Linux & macOS (Bash)"

    ```bash
    docker run -it ubuntu:22.04 bash
    ```

Once inside, try some commands:

```bash
pwd                    # You're in /
ls /                   # See the filesystem
apt-get update         # Update package manager
apt-get install -y curl
curl https://example.com   # Download something
exit                   # Leave the container
```

**Key Observations:**
- You're in a completely isolated Linux environment
- Your host system is untouched
- Any changes inside the container disappear when you exit

## Container Lifecycle

Containers move through these states:

```
Create → Start → Running → Stop → Exited (can restart) → Remove
```

Common commands (same syntax for Docker and Podman, replace `docker` with `podman` as needed):

=== "Windows (PowerShell)"

    ```powershell
    # Create and run a container
    docker run -d --name my-app ubuntu sleep 3600
    
    # List running containers
    docker ps
    
    # List all containers (including stopped)
    docker ps -a
    
    # Execute a command in a running container
    docker exec -it my-app bash
    
    # Stop a container
    docker stop my-app
    
    # Remove a container
    docker rm my-app
    ```

=== "Linux & macOS (Bash)"

    ```bash
    # Create and run a container
    docker run -d --name my-app ubuntu sleep 3600
    
    # List running containers
    docker ps
    
    # List all containers (including stopped)
    docker ps -a
    
    # Execute a command in a running container
    docker exec -it my-app bash
    
    # Stop a container
    docker stop my-app
    
    # Remove a container
    docker rm my-app
    ```

## Images vs. Containers

- **Image**: A template/blueprint (like a class in programming)
- **Container**: A running instance (like an object instantiated from a class)

Think: You buy a blueprint (image), then build a house (container). Multiple houses (containers) can use the same blueprint (image).

## What's Next?

In **Module 2: Fundamentals**, you'll learn:
- How images are structured (layers)
- How to find and pull images from registries
- Understanding image tags and versions

---

## Practice Exercises

Before moving on, try these:

1. ✅ Install Docker or Podman
2. ✅ Run `docker run hello-world`
3. ✅ Start an interactive Ubuntu container: `docker run -it ubuntu:22.04 bash`
4. ✅ Inside the container, run: `echo "Hello from inside the container"`
5. ✅ Exit the container: `exit`
6. ✅ List all containers (including the one you just exited): `docker ps -a`

Once you've completed these, you're ready for Module 2!
