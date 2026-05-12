# Basic App Example

A simple Flask web application containerized with Docker/Podman.

## What This Shows

- Building a Docker image from a Dockerfile
- Running a containerized application
- Exposing ports and accessing the application
- Basic container lifecycle

## Files

- `Dockerfile` - Container image definition
- `app.py` - Simple Flask web server
- `requirements.txt` - Python dependencies

## Quick Start

### Build the Image

```bash
docker build -t basic-app:latest .
```

Or with Podman:

```bash
podman build -t basic-app:latest .
```

### Run the Container

```bash
docker run -p 8000:8000 basic-app:latest
```

The application will be available at `http://localhost:8000`

### Test the Application

In another terminal:

```bash
curl http://localhost:8000/
curl http://localhost:8000/info
```

### Stop the Container

Press `Ctrl+C` in the terminal where the container is running, or in another terminal:

```bash
docker ps  # Find the CONTAINER ID
docker stop <CONTAINER_ID>
```

## What's Happening

1. `docker build` creates an image from the Dockerfile
2. `docker run` starts a new container from that image
3. `-p 8000:8000` maps port 8000 on your host to port 8000 in the container
4. The Flask app runs inside the isolated container
5. Your host system is completely unaffected

## Key Concepts

- **Image**: The blueprint (Dockerfile) → built image
- **Container**: A running instance of that image
- **Port Mapping**: `-p HOST:CONTAINER` connects your machine to the app
- **Isolation**: The app runs in its own environment with Python 3.11 and Flask installed

## Next Steps

- Modify `app.py` and rebuild the image to see changes
- Add more Flask routes
- Use Docker Compose to run multiple containers together
