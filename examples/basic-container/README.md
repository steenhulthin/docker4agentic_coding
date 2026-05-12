# Basic Container Example

A simple Python web server demonstrating containerization basics.

## What This Shows

- Building a Dockerfile
- Creating an image
- Running a container
- Port mapping
- Basic HTTP server in Python

## Quick Start

### Build the Image

=== "Windows (PowerShell)"

    ```powershell
    docker build -t basic-app:1.0 .
    ```

=== "Linux & macOS (Bash)"

    ```bash
    docker build -t basic-app:1.0 .
    ```

### Run the Container

=== "Windows (PowerShell)"

    ```powershell
    docker run -p 8000:8000 basic-app:1.0
    ```

=== "Linux & macOS (Bash)"

    ```bash
    docker run -p 8000:8000 basic-app:1.0
    ```

The server will start and listen on port 8000.

### Test It

In another terminal:

=== "Windows (PowerShell)"

    ```powershell
    # Test the main endpoint
    Invoke-WebRequest http://localhost:8000/
    
    # Test the API
    Invoke-WebRequest http://localhost:8000/api/status
    ```

=== "Linux & macOS (Bash)"

    ```bash
    # Test the main endpoint
    curl http://localhost:8000/
    
    # Test the API
    curl http://localhost:8000/api/status
    ```

Both should return JSON responses.

### Stop the Container

Press `Ctrl+C` in the terminal where the server is running.

## Key Concepts

- **Image:** The blueprint created by `docker build`
- **Container:** The running instance created by `docker run`
- **Port Mapping:** `-p 8000:8000` connects host port 8000 to container port 8000
- **Isolation:** The server runs completely isolated from your host system

## Files

- `Dockerfile` - Recipe for building the image
- `app.py` - Simple Python HTTP server
- `requirements.txt` - Python dependencies (empty in this case)

## Next Steps

Try modifying the code:

1. Change the JSON responses in `app.py`
2. Rebuild: `docker build -t basic-app:2.0 .`
3. Run: `docker run -p 8000:8000 basic-app:2.0`
4. Test the changes

This demonstrates how changes to code require rebuilding the image.
