# Module 2: Fundamentals

Now that you've run a container, let's understand how images work, where they come from, and how to use them.

## Images: Templates for Containers

An **image** is like a frozen snapshot of an entire system. It contains the OS, libraries, configuration—everything your application needs. Once you build an image, it doesn't change. You can run it a thousand times and get the same result every time.

Think of it this way: a recipe (image) produces the same dish (container) every time you cook it.

### How Images Are Built: Layers

Images are constructed in **layers**, each one stacking on top of the previous. This matters because:
- Docker/Podman caches each layer
- Changing line 5 only rebuilds layers 5 onward
- Smaller, focused layers = faster builds

Here's what a typical image looks like internally:

```dockerfile
FROM ubuntu:24.04              # Layer 1: Base OS (everything starts here)
RUN apt-get update             # Layer 2: Update package lists
RUN apt-get install -y python3.12  # Layer 3: Install Python
COPY app.py /app/              # Layer 4: Copy your code
CMD ["python3.12", "app.py"]   # Layer 5: Default command to run
```

**Why layers matter:** If you rebuild and only change line 4 (your code), Podman/Docker skip rebuilding layers 1-3. This is why rebuilds are usually fast.

## Registries: Where Images Live

Images are stored in **registries**—think of them as package repositories. Docker Hub is the default and free. When you run `podman run ubuntu:24.04`, it automatically downloads the `ubuntu:24.04` image from Docker Hub if you don't have it locally.

You can search, download (pull), and see what you have locally:

### Windows 11

=== "Podman"

    ```powershell
    # Search Docker Hub for images
    podman search ubuntu
    
    # Download (pull) an image
    podman pull python:3.12-slim
    
    # List images you have locally
    podman images
    ```

=== "Docker"

    ```powershell
    # Search Docker Hub for images
    docker search ubuntu
    
    # Download (pull) an image
    docker pull python:3.12-slim
    
    # List images you have locally
    docker images
    ```

### Linux & macOS

=== "Podman"

    ```bash
    # Search Docker Hub for images
    podman search ubuntu
    
    # Download (pull) an image
    podman pull python:3.12-slim
    
    # List images you have locally
    podman images
    ```

=== "Docker"

    ```bash
    # Search Docker Hub for images
    docker search ubuntu
    
    # Download (pull) an image
    docker pull python:3.12-slim
    
    # List images you have locally
    docker images
    ```

### Understanding Image Tags

When you see `python:3.12-slim`, that's an image name with a **tag**. The tag specifies the version:

- `ubuntu:latest` - Most recent version (default if you don't specify a tag)
- `python:3.12-slim` - Python 3.12 in a minimal image (smaller than `3.12`)
- `postgres:15` - PostgreSQL version 15

**Pro tip:** Always specify a tag. Using `ubuntu:latest` in production means you don't know what version will run tomorrow when Docker Hub updates it.

## Running Containers from Images

When you run a container, here's what happens behind the scenes:

1. Podman/Docker checks if the image exists locally
2. If not, it downloads from Docker Hub
3. It creates a new container instance
4. It runs the command you specified

### Windows 11

=== "Podman"

    ```powershell
    # Run a command and exit
    podman run python:3.12-slim python -c "print('Hello from Python 3.12')"
    
    # Run interactively (you get a shell)
    podman run -it ubuntu:24.04 bash
    
    # Run in the background
    podman run -d --name web-server nginx
    ```

=== "Docker"

    ```powershell
    # Run a command and exit
    docker run python:3.12-slim python -c "print('Hello from Python 3.12')"
    
    # Run interactively (you get a shell)
    docker run -it ubuntu:24.04 bash
    
    # Run in the background
    docker run -d --name web-server nginx
    ```

### Linux & macOS

=== "Podman"

    ```bash
    # Run a command and exit
    podman run python:3.12-slim python -c "print('Hello from Python 3.12')"
    
    # Run interactively (you get a shell)
    podman run -it ubuntu:24.04 bash
    
    # Run in the background
    podman run -d --name web-server nginx
    ```

=== "Docker"

    ```bash
    # Run a command and exit
    docker run python:3.12-slim python -c "print('Hello from Python 3.12')"
    
    # Run interactively (you get a shell)
    docker run -it ubuntu:24.04 bash
    
    # Run in the background
    docker run -d --name web-server nginx
    ```

## Common Flags You'll Use

| Flag | What It Does |
|------|-------------|
| `-it` | Interactive terminal—you can type in the container |
| `-d` | Run in the background (detached) |
| `--name my-app` | Give the container a name (easier to reference) |
| `-p 8000:8000` | Map port 8000 on your machine to port 8000 in container |
| `-e VAR=value` | Set an environment variable |
| `-v /host:/container` | Mount a folder from your machine into the container |

## What's Next?

In **Module 3: Containerizing Applications**, you'll stop using pre-built images and create your own by writing a Dockerfile.

---

**Key Takeaway:** Images are immutable blueprints. Registries store them. Containers are running instances of those images. When you understand this relationship, everything else clicks into place.
