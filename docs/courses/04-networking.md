# Module 4: Multi-Container Networking

Run multiple containers that communicate with each other using Docker Compose.

## Docker Compose Basics

**Docker Compose** lets you define multiple containers in a YAML file.

### Simple Example

```yaml
version: '3'
services:
  web:
    image: python:3.11
    ports:
      - "8000:8000"
    command: python -m http.server 8000
  
  database:
    image: postgres:15
    environment:
      POSTGRES_PASSWORD: secret
```

### Running

=== "Windows (PowerShell)"

    ```powershell
    # Start all services
    docker-compose up -d
    
    # View logs
    docker-compose logs -f
    
    # Stop all services
    docker-compose down
    ```

=== "Linux & macOS (Bash)"

    ```bash
    # Start all services
    docker-compose up -d
    
    # View logs
    docker-compose logs -f
    
    # Stop all services
    docker-compose down
    ```

## Container Networking

Services in Compose communicate by service name:

```yaml
services:
  app:
    image: myapp
    environment:
      DATABASE_URL: postgres://db:5432/mydb
  
  db:
    image: postgres:15
```

The `app` service connects to `db` via hostname `db` automatically.

## Volumes: Persistent Storage

Volumes keep data alive when containers stop:

```yaml
services:
  database:
    image: postgres:15
    volumes:
      - postgres_data:/var/lib/postgresql/data

volumes:
  postgres_data:
```

## What's Next?

In **Module 5: Agent Harness Setup**, you'll apply these concepts to containerize Claude Code or Open Code.

---

**Key Takeaway:** Compose makes multi-container systems simple and reproducible.
