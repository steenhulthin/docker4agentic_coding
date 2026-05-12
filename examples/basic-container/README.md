# Basic Container Example

A simple Python web server showing the containerization workflow in action.

This example runs on **Ubuntu 24.04 LTS with Python 3.12**—the same versions you'd use in production. You'll build an image from a Dockerfile, run it as a container, and test it locally.

## What You'll Learn

- How to write a Dockerfile (the recipe for building images)
- Building an image from a Dockerfile
- Running a container from that image
- Port mapping (connecting your machine to the container)
- How changes to code require a rebuild

## Build the Image

### Windows 11

=== "Podman"

    ```powershell
    podman build -t basic-app:1.0 .
    ```

=== "Docker"

    ```powershell
    docker build -t basic-app:1.0 .
    ```

### Linux & macOS

=== "Podman"

    ```bash
    podman build -t basic-app:1.0 .
    ```

=== "Docker"

    ```bash
    docker build -t basic-app:1.0 .
    ```

The build process reads the Dockerfile and creates a reusable image. This takes a moment the first time (downloading Ubuntu, installing Python, etc.). Subsequent builds are faster because Podman/Docker caches each layer.

## Run the Container

Start a container from the image you just built:

### Windows 11

=== "Podman"

    ```powershell
    podman run -p 8000:8000 basic-app:1.0
    ```

=== "Docker"

    ```powershell
    docker run -p 8000:8000 basic-app:1.0
    ```

### Linux & macOS

=== "Podman"

    ```bash
    podman run -p 8000:8000 basic-app:1.0
    ```

=== "Docker"

    ```bash
    docker run -p 8000:8000 basic-app:1.0
    ```

You should see:
```
Server running on http://localhost:8000
```

The container is now running. Your host machine has no Python installed (well, maybe it does, but the container doesn't care). The server is isolated, completely self-contained.

## Test the Server

Open another terminal and test it:

### Windows 11

```powershell
# Test the root endpoint
Invoke-WebRequest http://localhost:8000/

# Test the status API
Invoke-WebRequest http://localhost:8000/api/status
```

### Linux & macOS

```bash
# Test the root endpoint
curl http://localhost:8000/

# Test the status API
curl http://localhost:8000/api/status
```

Both endpoints return JSON. Try it—that's a containerized service running.

## Stop the Container

Go back to the terminal where the server is running and press `Ctrl+C`. The container stops and is removed.

## How It All Works

1. **Dockerfile** - A recipe that says "start with Ubuntu 24.04, install Python 3.12, copy these files, run this command"
2. **Image** - The result of building the Dockerfile. It's a snapshot of everything needed to run the app. Immutable and reusable.
3. **Container** - When you run an image, you get a container. That's the actual running process. You can run the same image multiple times to get multiple containers.
4. **Port mapping** `-p 8000:8000` - Says "connect port 8000 on my machine to port 8000 inside the container"

The key insight: the container has no idea it's running inside your machine. It just sees itself as a normal Linux system with Python 3.12.

## Try Modifying It

Change the responses in `app.py`:

### Linux & macOS

```bash
# Edit app.py (change the JSON responses)
nano app.py

# Rebuild the image with a new version
podman build -t basic-app:2.0 .

# Run the new version
podman run -p 8000:8000 basic-app:2.0
```

### Windows 11

```powershell
# Edit app.py (change the JSON responses)
notepad app.py

# Rebuild the image with a new version
podman build -t basic-app:2.0 .

# Run the new version
podman run -p 8000:8000 basic-app:2.0
```

Visit `http://localhost:8000/` again. You'll see your changes.

**This is the workflow:** Code → Rebuild → Run → Test. Once you understand this cycle, containerization makes sense.

## Files in This Example

- **Dockerfile** - Instructions for building the image (Ubuntu 24.04 + Python 3.12)
- **app.py** - Simple HTTP server using Python's stdlib
- **requirements.txt** - Python packages (empty here; stdlib only)
