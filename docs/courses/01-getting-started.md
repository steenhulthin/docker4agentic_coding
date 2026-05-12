# Module 1: Getting Started

Before you can run containerized environments, you need to install a container runtime. This module gets you set up and shows you your first container in action.

## What Is Containerization?

Imagine you want to run a project that needs Python 3.12, PostgreSQL, and a specific Node version. You could install all that on your machine, but then your next project needs Python 3.9 and PostgreSQL 14, and now you've got version conflicts, cleanup headaches, and a system that's hard to reproduce on a colleague's machine.

**Containers solve this.** A container packages your entire environment—OS, libraries, runtime, everything—into a self-contained unit. It's like a mini-Linux computer that only exists inside your machine. When you start a container, you get a clean slate. When you stop it, it vanishes, leaving your host system completely untouched.

**Why this matters:** Your host system stays clean. Your projects stay isolated. Different projects can use different versions of everything. And when you're done, there's nothing left behind.

## Podman vs. Docker

Both are container runtimes that do the same job with slightly different approaches:

| Feature | Podman | Docker |
|---------|--------|--------|
| Architecture | Daemon-less | Daemon-based (background service) |
| Root Privilege | Can run rootless (recommended) | Daemon runs as root |
| Industry Usage | Growing, modern approach | Established standard |
| Command Syntax | Standard (both use `podman` or `docker`) | Standard (both use `podman` or `docker`) |

**For this course:** The commands are identical. You'll see `podman` examples, but you can replace it with `docker` and everything works the same way. We start with Podman because it's simpler—no background daemon to manage—but both are equally capable.

## Installation

### Windows 11

=== "Podman"

    1. Download [Podman for Windows](https://podman.io/docs/installation#windows)
    2. Run the installer and follow the prompts
    3. Open PowerShell and verify:
    ```powershell
    podman --version
    podman run hello-world
    ```
    Done. No daemon to manage, no background services—just podman.

=== "Docker"

    1. Download [Docker Desktop for Windows](https://www.docker.com/products/docker-desktop)
    2. Run the installer and follow prompts
    3. Restart your computer
    4. Open PowerShell and verify:
    ```powershell
    docker --version
    docker run hello-world
    ```

### Linux (Ubuntu/Debian)

=== "Podman"

    ```bash
    # Install Podman
    sudo apt-get update
    sudo apt-get install -y podman podman-compose
    
    # Enable rootless mode (recommended—run without sudo)
    podman system migrate
    
    # Verify
    podman --version
    podman run hello-world
    ```
    You now have a daemon-less container runtime. No background service needed.

=== "Docker"

    ```bash
    # Install Docker
    sudo apt-get update
    sudo apt-get install -y docker.io docker-compose
    
    # Add your user to the docker group (lets you use docker without sudo)
    sudo usermod -aG docker $USER
    newgrp docker
    
    # Verify
    docker --version
    docker run hello-world
    ```

### macOS

=== "Podman"

    ```bash
    # Install Podman
    brew install podman
    
    # Initialize and start Podman VM
    podman machine init
    podman machine start
    
    # Verify
    podman --version
    podman run hello-world
    ```

=== "Docker"

    **With Homebrew:**
    
    ```bash
    # Install Docker CLI and Colima (the runtime)
    brew install docker colima
    
    # Start the Colima runtime
    colima start
    
    # Verify
    docker --version
    docker run hello-world
    ```
    
    **Or:** Download [Docker Desktop for Mac](https://www.docker.com/products/docker-desktop) instead.

## Your First Container

Let's run your first container. We'll use Ubuntu 24.04 (the current LTS):

### Windows 11

=== "Podman"

    ```powershell
    podman run -it ubuntu:24.04 bash
    ```

=== "Docker"

    ```powershell
    docker run -it ubuntu:24.04 bash
    ```

### Linux & macOS

=== "Podman"

    ```bash
    podman run -it ubuntu:24.04 bash
    ```

=== "Docker"

    ```bash
    docker run -it ubuntu:24.04 bash
    ```

You're now inside a container—a fresh, isolated Ubuntu 24.04 system. Try these commands:

```bash
pwd                         # You're in the root directory
ls /                        # See the filesystem
cat /etc/os-release         # Confirm Ubuntu 24.04
apt-get update              # Update the package manager
apt-get install -y curl     # Install curl
curl https://example.com    # Download something
exit                        # Leave the container
```

**What just happened:**

- You started a container with its own Linux filesystem
- You installed a package (`curl`) inside it
- Your host system is completely unchanged
- When you exited, the container stopped and all changes disappeared

That's the power of containers. Clean isolation, every time.

## Container Lifecycle

Containers have a lifecycle. They're created, they run, they stop, and they can be removed. Here's how to manage them:

### Windows 11

=== "Podman"

    ```powershell
    # Create and run a container in the background
    podman run -d --name my-app ubuntu:24.04 sleep 3600
    
    # List running containers
    podman ps
    
    # List all containers (including stopped ones)
    podman ps -a
    
    # Execute a command in the running container
    podman exec -it my-app bash
    
    # Stop the container
    podman stop my-app
    
    # Remove the container
    podman rm my-app
    ```

=== "Docker"

    ```powershell
    # Create and run a container in the background
    docker run -d --name my-app ubuntu:24.04 sleep 3600
    
    # List running containers
    docker ps
    
    # List all containers (including stopped ones)
    docker ps -a
    
    # Execute a command in the running container
    docker exec -it my-app bash
    
    # Stop the container
    docker stop my-app
    
    # Remove the container
    docker rm my-app
    ```

### Linux & macOS

=== "Podman"

    ```bash
    # Create and run a container in the background
    podman run -d --name my-app ubuntu:24.04 sleep 3600
    
    # List running containers
    podman ps
    
    # List all containers (including stopped ones)
    podman ps -a
    
    # Execute a command in the running container
    podman exec -it my-app bash
    
    # Stop the container
    podman stop my-app
    
    # Remove the container
    podman rm my-app
    ```

=== "Docker"

    ```bash
    # Create and run a container in the background
    docker run -d --name my-app ubuntu:24.04 sleep 3600
    
    # List running containers
    docker ps
    
    # List all containers (including stopped ones)
    docker ps -a
    
    # Execute a command in the running container
    docker exec -it my-app bash
    
    # Stop the container
    docker stop my-app
    
    # Remove the container
    docker rm my-app
    ```

**Breaking this down:**

- `run -d` - Run in the background (detached mode)
- `--name my-app` - Give the container a name so you can reference it later
- `sleep 3600` - The container keeps running for an hour (stays alive so you can use `exec`)
- `ps` - List containers (like `ls` for containers)
- `exec` - Run a command inside a running container (without starting a new one)
- `stop` - Gracefully stop the container
- `rm` - Delete the container

## Images vs. Containers

This is one of the most important concepts, so let's nail it down:

- **Image:** A snapshot—a complete, immutable package with an OS, libraries, and everything your app needs. It's like a blueprint or a recipe.
- **Container:** A running instance of an image. It's what you actually execute. Think of it like an instance of a class in programming.

**Concrete example:** You download the `ubuntu:24.04` image. That image is the same whether you run it once or a hundred times. Every time you run it, you get a fresh container—a new isolated environment. Multiple containers from the same image don't interfere with each other.

## What's Next?

In **Module 2: Fundamentals**, you'll learn:
- How images are structured (layers)
- How to find and pull images from registries
- Understanding image tags and versions

---

## Practice Exercises

Before moving on to Module 2, complete these hands-on tasks:

1. ✅ **Install:** Complete the installation steps above (Podman or Docker)

2. ✅ **Run hello-world:** Verify your installation:
   ```bash
   podman run hello-world   # or: docker run hello-world
   ```

3. ✅ **Interactive session:** Start an interactive Ubuntu container:
   ```bash
   podman run -it ubuntu:24.04 bash
   ```

4. ✅ **Inside the container:** Run a command:
   ```bash
   echo "I'm running inside a container"
   cat /etc/os-release  # Confirm it's Ubuntu 24.04
   ```

5. ✅ **Exit:** Type `exit` to leave the container

6. ✅ **List containers:** See all containers (including the one you just exited):
   ```bash
   podman ps -a
   ```

You should see your container listed there with status "Exited". That's the entire lifecycle—run, use it, exit, it stays there until you delete it.

If you get stuck or see errors, check the [Troubleshooting](../resources/troubleshooting.md) section. Once you've completed these exercises, you're ready for **Module 2: Fundamentals**.
