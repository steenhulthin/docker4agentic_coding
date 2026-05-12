# Module 3: Containerizing Applications

Learn to build custom Docker images with Dockerfiles.

## Dockerfile Basics

A **Dockerfile** is a recipe for building an image. Each line creates a layer.

### Minimal Example

```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY . .
RUN pip install -r requirements.txt
CMD ["python", "app.py"]
```

**Line-by-line:**
- `FROM` - Base image to start from
- `WORKDIR` - Working directory inside container
- `COPY` - Copy files from host to container
- `RUN` - Execute commands during build
- `CMD` - Default command when running

### Building an Image

=== "Windows (PowerShell)"

    ```powershell
    # Build image named 'my-app'
    docker build -t my-app:1.0 .
    
    # Run the image
    docker run my-app:1.0
    ```

=== "Linux & macOS (Bash)"

    ```bash
    # Build image named 'my-app'
    docker build -t my-app:1.0 .
    
    # Run the image
    docker run my-app:1.0
    ```

## Best Practices

1. **Use specific base image tags** (not `latest`)
   ```dockerfile
   FROM python:3.11-slim  # Good
   FROM python:latest     # Avoid
   ```

2. **Minimize layers** - Fewer layers = smaller images
   ```dockerfile
   # Good (one layer)
   RUN apt-get update && apt-get install -y curl && rm -rf /var/lib/apt/lists/*
   
   # Avoid (three layers)
   RUN apt-get update
   RUN apt-get install -y curl
   RUN rm -rf /var/lib/apt/lists/*
   ```

3. **Copy dependencies first** - Leverage layer caching
   ```dockerfile
   COPY requirements.txt .
   RUN pip install -r requirements.txt
   COPY . .  # Application code last
   ```

4. **Use .dockerignore** - Exclude unnecessary files
   ```
   __pycache__
   *.pyc
   .git
   .env
   ```

## Multi-Stage Builds (Optional Deep-Dive)

For more on optimizing large applications, see the Deep-Dives section.

## What's Next?

In **Module 4: Multi-Container Networking**, you'll learn:
- How to run multiple containers together
- Docker Compose for orchestration
- Container communication

---

**Practice:** Build a custom image for a simple application.
