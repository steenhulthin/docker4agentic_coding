# Module 3: Custom Images

So far you've used pre-built images from Docker Hub. Now you'll create your own by writing a Dockerfile—the recipe that builds an image.

## Writing a Dockerfile

A **Dockerfile** is a text file with instructions that build an image. Each instruction creates a layer. Here's a working example:

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY app.py .
CMD ["python3.12", "app.py"]
```

**What each line does:**
- `FROM python:3.12-slim` - Start with Python 3.12 (slim = minimal image, faster downloads)
- `WORKDIR /app` - Set working directory to `/app` inside the container
- `COPY requirements.txt .` - Copy requirements from your machine into the container
- `RUN pip install -r requirements.txt` - Install Python packages (executes during build)
- `COPY app.py .` - Copy your application code
- `CMD ["python3.12", "app.py"]` - Default command when the container runs

The order matters because of layer caching. You'll see why in a moment.

## Building an Image

Once you've written a Dockerfile, you build it:

### Windows 11

=== "Podman"

    ```powershell
    # Build the image and tag it 'my-app:1.0'
    podman build -t my-app:1.0 .
    
    # Run the image
    podman run my-app:1.0
    ```

=== "Docker"

    ```powershell
    # Build the image and tag it 'my-app:1.0'
    docker build -t my-app:1.0 .
    
    # Run the image
    docker run my-app:1.0
    ```

### Linux & macOS

=== "Podman"

    ```bash
    # Build the image and tag it 'my-app:1.0'
    podman build -t my-app:1.0 .
    
    # Run the image
    podman run my-app:1.0
    ```

=== "Docker"

    ```bash
    # Build the image and tag it 'my-app:1.0'
    docker build -t my-app:1.0 .
    
    # Run the image
    docker run my-app:1.0
    ```

The `-t` flag tags your image (gives it a name and version). The `.` at the end means "look for Dockerfile in the current directory."

## Best Practices: Write Images That Don't Waste Time

### 1. Pin Your Base Image (Never Use `latest`)

```dockerfile
FROM python:3.12-slim  # ✓ Good - You know what version you get
FROM python:latest     # ✗ Bad - Changes when Docker Hub updates
```

Using `latest` means your builds become unpredictable. Today's build uses Python 3.12, next month it uses 3.13, and your app breaks.

### 2. Order Matters: Dependencies Before Code

```dockerfile
# ✓ Good - Leverages caching
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY app.py .

# ✗ Bad - Rebuilds pip install every time you change your code
COPY . .
RUN pip install -r requirements.txt
```

When you change `app.py`, Podman/Docker see that line 3 changed, so they rebuild from layer 3 onward. If you have `COPY . .` before `RUN pip install`, changing your code triggers a full pip install (slow). But if pip install comes first, changing code doesn't touch that layer (fast rebuild).

### 3. Keep Images Lean

Each layer adds to your image size. Combine commands when it makes sense:

```dockerfile
# ✓ Good - One layer, cleaned up after
RUN apt-get update && apt-get install -y curl && rm -rf /var/lib/apt/lists/*

# ✗ Bad - Two layers (apt cache bloats layer 2)
RUN apt-get update && apt-get install -y curl
RUN rm -rf /var/lib/apt/lists/*
```

### 4. Use `.dockerignore`

Create a `.dockerignore` file to exclude files from being copied into the image:

```
__pycache__
*.pyc
*.log
.git
.env
node_modules
```

This works like `.gitignore`—it prevents unnecessary files from being added to your image, keeping it smaller and builds faster.

## What's Next?

In **Module 4: Networking**, you'll run multiple containers that talk to each other using Docker Compose.

---

**Next Exercise:** Build your own image using the basic-container example from Module 1 as a reference. Try changing the code and rebuilding—you'll see layer caching in action.
