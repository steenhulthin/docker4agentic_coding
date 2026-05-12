# GUI in Containers: Running Graphical Applications

Sometimes your containerized agent needs a GUI—not a web dashboard, but actual graphical applications. VSCode, Vim with plugins, a browser, or specialized tools. This deep-dive shows how to run GUI applications inside containers and interact with them from your host.

## Why Run GUIs in Containers?

**Isolation:** The GUI application runs inside the container. No system pollution. When you stop the container, the app is gone.

**Reproducibility:** Same GUI, same version, same configuration. Everyone's VSCode is identical.

**Consistency:** GUI apps that depend on system libraries? Containerized, they work everywhere.

**Cleanup:** Done with that IDE? Stop the container. Everything—config, extensions, cache—is isolated.

## X11 Forwarding: Display Server Access

X11 is the display protocol used on Linux and macOS. To run a GUI application in a container, you forward the container's display socket to your host's display server.

The idea: The container has a GUI app, your host renders it on your screen.

### How It Works

1. Your host runs an X11 server (already running on Linux/macOS)
2. You mount the X11 socket into the container
3. The container's GUI app connects to your host's X server
4. Your monitor shows the GUI

### Dockerfile for GUI Apps

```dockerfile
FROM ubuntu:24.04

WORKDIR /workspace

# Install X11 libraries and basic tools
RUN apt-get update && apt-get install -y \
    xauth \
    x11-apps \
    && rm -rf /var/lib/apt/lists/*

# Set up for X11 (non-root user to run GUI safely)
RUN useradd -m -s /bin/bash xuser

USER xuser
VOLUME /workspace
CMD ["/bin/bash"]
```

The key: install `xauth` (X11 authentication) and `x11-apps` (basic X11 utilities for testing).

### Running with X11 Forwarding

#### Linux & macOS

=== "Podman"

    ```bash
    # Build the image
    podman build -t gui-container .
    
    # Run with X11 forwarding
    podman run -it \
      -e DISPLAY=$DISPLAY \
      -v /tmp/.X11-unix:/tmp/.X11-unix \
      -v $HOME/.Xauthority:/home/xuser/.Xauthority \
      gui-container
    ```

=== "Docker"

    ```bash
    # Build the image
    docker build -t gui-container .
    
    # Run with X11 forwarding
    docker run -it \
      -e DISPLAY=$DISPLAY \
      -v /tmp/.X11-unix:/tmp/.X11-unix \
      -v $HOME/.Xauthority:/home/xuser/.Xauthority \
      gui-container
    ```

#### Windows 11

Windows doesn't have native X11. You'll need an X server like **VcXsrv** or **Xming**, or use WSL2 with X11 forwarding enabled.

For this example, we recommend using **VSCode Remote Containers** extension instead (see below), which abstracts away X11 complexity on Windows.

## Example: VSCode in a Container

VSCode is the primary use case. Instead of using X11 forwarding directly, VSCode's Remote Containers extension handles everything for you.

### Setup: VSCode Remote Containers Extension

1. **Install the extension:** Open VSCode, go to Extensions, search "Remote - Containers", install it.

2. **Create `.devcontainer/devcontainer.json`:**

```json
{
  "name": "Agent Development",
  "image": "python:3.12-slim",
  "features": {
    "ghcr.io/devcontainers/features/git:1": {},
    "ghcr.io/devcontainers/features/common-utils:2": {}
  },
  "customizations": {
    "vscode": {
      "extensions": [
        "ms-python.python",
        "ms-python.vscode-pylance"
      ]
    }
  },
  "remoteUser": "root",
  "postCreateCommand": "pip install anthropic"
}
```

3. **Open folder in container:** Command Palette → "Dev Containers: Reopen in Container"

VSCode now runs inside a container. Your workspace is mounted. Extensions are installed inside the container. When you close the container, everything is cleaned up.

**This is the recommended approach for development.**

### Manual X11 Approach (Linux/macOS)

If you prefer manual X11 forwarding:

```dockerfile
FROM python:3.12-slim

WORKDIR /workspace

# Install X11 and VSCode dependencies
RUN apt-get update && apt-get install -y \
    xauth xterm \
    curl gpg \
    && rm -rf /var/lib/apt/lists/*

# Download and install VSCode
RUN curl https://code.visualstudio.com/sha/download?build=stable&os=linux-x64 \
    | tar xz -C /opt/

USER root
ENV DISPLAY=:0
CMD ["/opt/VSCode-linux-x64/bin/code", "--no-sandbox"]
```

Run it:

```bash
podman run -it \
  -e DISPLAY=$DISPLAY \
  -v /tmp/.X11-unix:/tmp/.X11-unix \
  -v $HOME/.Xauthority:/home/user/.Xauthority \
  -v $HOME/projects:/workspace \
  vscode-container
```

VSCode opens on your host display.

## Testing X11 Forwarding

Before running complex apps, test that X11 works:

```bash
podman run -it \
  -e DISPLAY=$DISPLAY \
  -v /tmp/.X11-unix:/tmp/.X11-unix \
  -v $HOME/.Xauthority:/home/user/.Xauthority \
  gui-container \
  xeyes
```

A simple window with eyes that follow your cursor should appear. If it doesn't, X11 forwarding isn't working.

## Web-Based GUIs (Teaser)

Instead of X11 forwarding, you can expose web services from your container. This works on Windows and is often simpler.

**Example: Jupyter Notebook in a container**

```dockerfile
FROM python:3.12-slim

RUN pip install jupyter numpy pandas
EXPOSE 8888
CMD ["jupyter", "notebook", "--ip=0.0.0.0", "--allow-root", "--no-browser"]
```

Run it:

```bash
docker run -it -p 8888:8888 jupyter-container
```

Jupyter opens in your browser. No X11 needed.

This pattern works for:
- **Jupyter Lab** - Interactive notebooks
- **Streamlit** - Data dashboards
- **Flask/Django admin** - Web UIs
- **Grafana** - Monitoring dashboards

**Limitation:** Web UIs work on any OS, but they're different from desktop applications. For VSCode, IDEs, and native desktop apps, use DevContainers or X11.

## Common Issues

### X11: "Cannot connect to display"

**Problem:** X11 socket isn't mounted or permission denied.

**Solution:**
```bash
# Make sure DISPLAY is set
echo $DISPLAY  # Should show :0 or similar

# Mount both socket and auth
-v /tmp/.X11-unix:/tmp/.X11-unix \
-v $HOME/.Xauthority:/home/user/.Xauthority
```

### X11: Permission denied on socket

**Problem:** User inside container can't read the X socket.

**Solution:** Run as root or ensure user permissions match:
```bash
podman run -it --user root ...
```

### VSCode Remote: "Cannot connect to Docker"

**Problem:** VSCode extension can't reach your container runtime.

**Solution:**
- Ensure Docker/Podman daemon is running
- For Podman users: VSCode Remote might default to Docker. Update `.devcontainer/devcontainer.json` with explicit `"remoteUser": "root"`

## Recommendation: VSCode Remote Containers

**For development:** Use VSCode Remote Containers extension. It's the simplest, cleanest approach. Your entire development environment is a container. Extensions, debuggers, linters, all inside.

**For other GUIs:** X11 forwarding works on Linux/macOS. Windows users can use WSL2 with X11, or switch to web-based tools.

## What's Next?

You now know:
- How to containerize GUI applications
- X11 forwarding for desktop apps
- VSCode Remote Containers for development
- Web-based alternatives for dashboards and monitoring

Combine this with your agent harness: the agent develops code inside a container with VSCode as its IDE, persists results to PostgreSQL, and everything is version-controlled in git.

---

**Key Takeaway:** Don't install development tools on your host. Containerize them. VSCode, Python, Node, databases—all in one reproducible, disposable container. When you're done, one command cleans everything up.
