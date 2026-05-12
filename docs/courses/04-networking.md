# Module 4: Networking & Multi-Container

So far, you've run single containers. Real applications need multiple services—a web server, a database, maybe a cache. Docker Compose makes managing multiple containers simple.

## Docker Compose: Orchestrating Multiple Containers

**Docker Compose** is a tool that lets you define multiple containers in a single YAML file, then start them all at once. It handles networking, volumes, and environment variables for you.

Here's what a basic Compose file looks like:

```yaml
version: '3.8'

services:
  web:
    image: python:3.12-slim
    ports:
      - "8000:8000"
    command: python -m http.server 8000
    depends_on:
      - database
  
  database:
    image: postgres:15
    environment:
      POSTGRES_PASSWORD: secret
      POSTGRES_DB: myapp
    volumes:
      - db_data:/var/lib/postgresql/data

volumes:
  db_data:
```

This defines two services: a Python web server and a PostgreSQL database. When you run it, Compose creates both, sets up networking between them, and manages their lifecycle together.

## Running Docker Compose

### Windows 11

=== "Podman"

    ```powershell
    # Start all services in the background
    podman-compose up -d
    
    # View logs from all services
    podman-compose logs -f
    
    # Stop all services
    podman-compose down
    
    # Stop and remove volumes (careful—deletes data!)
    podman-compose down -v
    ```

=== "Docker"

    ```powershell
    # Start all services in the background
    docker-compose up -d
    
    # View logs from all services
    docker-compose logs -f
    
    # Stop all services
    docker-compose down
    
    # Stop and remove volumes (careful—deletes data!)
    docker-compose down -v
    ```

### Linux & macOS

=== "Podman"

    ```bash
    # Start all services in the background
    podman-compose up -d
    
    # View logs from all services
    podman-compose logs -f
    
    # Stop all services
    podman-compose down
    
    # Stop and remove volumes (careful—deletes data!)
    podman-compose down -v
    ```

=== "Docker"

    ```bash
    # Start all services in the background
    docker-compose up -d
    
    # View logs from all services
    docker-compose logs -f
    
    # Stop all services
    docker-compose down
    
    # Stop and remove volumes (careful—deletes data!)
    docker-compose down -v
    ```

## Networking: Containers Talking to Each Other

Here's the magic: containers in the same Compose file can reach each other **by service name**.

```yaml
services:
  app:
    image: myapp
    environment:
      DATABASE_URL: postgres://database:5432/myapp
  
  database:
    image: postgres:15
```

Inside the `app` container, the database is reachable as `database:5432`. Compose automatically creates a network and adds DNS entries so each service can find the others.

**Why this matters:** You don't hardcode IP addresses. You don't worry about port collisions. Services just refer to each other by name, and Compose handles the networking.

## Volumes: Data That Survives Container Restarts

When a container stops, its data is gone (remember Module 1?). **Volumes** let you store data outside the container so it persists.

```yaml
services:
  database:
    image: postgres:15
    volumes:
      - postgres_data:/var/lib/postgresql/data
    environment:
      POSTGRES_PASSWORD: secret

volumes:
  postgres_data:
```

The `postgres_data` volume is stored on your machine. Stop the container, start it again, and your data is still there. Delete the container, and the data remains (until you explicitly remove the volume).

**Without volumes:**
- Stop container → data gone
- Start new container → empty database

**With volumes:**
- Stop container → data saved
- Start container → data restored

## Common Compose Commands

```bash
podman-compose up        # Start services (foreground, see logs in real-time)
podman-compose up -d     # Start services (background)
podman-compose ps        # List running services
podman-compose logs -f   # Tail logs from all services
podman-compose exec web bash  # Run a command in the 'web' service
podman-compose down      # Stop all services
podman-compose restart   # Restart all services
```

## What's Next?

In **Module 5: Agent Harness Setup**, you'll use Compose to run Claude Code or Open Code inside a container alongside supporting services.

---

**Key Insight:** Compose turns "run these containers with these connections" into a single declarative file. Version control it, share it with your team, and everyone has identical environments.
