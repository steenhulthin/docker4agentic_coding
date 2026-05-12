# VCS & Container Setup: Git as Source of Truth

Your git repository contains everything needed to rebuild your entire development environment from scratch. No hidden installation steps, no "works on my machine" mysteries. Clone the repo, build the containers, and you're working in an identical environment.

This is "Container as Source of Truth."

## The Problem: Reproducible Environments

Imagine sharing your containerized project with a teammate:

**Without this pattern:**
- "Clone the repo"
- "Oh, install Node 20 globally"
- "And also, you need Docker 25+"
- "And set this environment variable..."
- And some steps are forgotten or outdated

**With this pattern:**
- Clone the repo
- `docker-compose up`
- You're working in an identical environment

Everything the container needs to run is in git. No external setup required.

## The Container as Source of Truth

Your git repository becomes the single source of truth:

```
your-project/
├── Dockerfile          # Agent environment definition
├── docker-compose.yml  # Services and configuration
├── .dockerignore       # What to exclude from image
├── .env.example        # Sample environment variables (no secrets)
├── .gitignore          # Exclude .env, volumes, build artifacts
└── src/                # Your actual code/project files
```

When you clone this repo, you have everything. No external dependencies, no setup docs to follow. The `Dockerfile` and `compose.yml` describe the entire environment.

## Example: A Complete Containerized Project

Let's build a realistic project: an agent that maintains a Python project, with PostgreSQL for persistence.

### Repository Structure

```
my-agent-project/
├── Dockerfile
├── docker-compose.yml
├── .env.example
├── .dockerignore
├── .gitignore
├── src/
│   ├── agent.py        # Your agent harness
│   ├── database.py     # DB access layer
│   └── config.py       # Configuration loading
├── db/
│   └── init.sql        # Schema initialization
└── README.md           # How to use this repo
```

### Dockerfile

```dockerfile
FROM python:3.12-slim

WORKDIR /workspace

# Install system dependencies
RUN apt-get update && apt-get install -y \
    git curl postgresql-client \
    && rm -rf /var/lib/apt/lists/*

# Install Python dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

VOLUME /workspace
CMD ["/bin/bash"]
```

### docker-compose.yml

```yaml
version: '3.8'

services:
  agent:
    build: .
    container_name: my-agent
    volumes:
      - .:/workspace
    environment:
      - DATABASE_URL=${DATABASE_URL:-postgresql://agent:secret@db:5432/agent_db}
      - ANTHROPIC_API_KEY=${ANTHROPIC_API_KEY}
    depends_on:
      - db
    stdin_open: true
    tty: true

  db:
    image: postgres:15-alpine
    container_name: my-agent-db
    environment:
      - POSTGRES_USER=${POSTGRES_USER:-agent}
      - POSTGRES_PASSWORD=${POSTGRES_PASSWORD:-secret}
      - POSTGRES_DB=${POSTGRES_DB:-agent_db}
    volumes:
      - postgres_data:/var/lib/postgresql/data
      - ./db/init.sql:/docker-entrypoint-initdb.d/init.sql
    ports:
      - "${DB_PORT:-5432}:5432"

volumes:
  postgres_data:
```

### .env.example

```bash
# Copy this to .env and fill in your values
# .env is in .gitignore and never committed

# API keys
ANTHROPIC_API_KEY=your-key-here

# Database settings
POSTGRES_USER=agent
POSTGRES_PASSWORD=secret
POSTGRES_DB=agent_db
DATABASE_URL=postgresql://agent:secret@db:5432/agent_db
DB_PORT=5432
```

### .gitignore

```
# Environment variables (never commit secrets)
.env
.env.local

# Build artifacts
__pycache__/
*.pyc
.pytest_cache/
.coverage

# Container volumes (data is ephemeral or backed up separately)
postgres_data/

# IDE
.vscode/
.idea/

# OS
.DS_Store
Thumbs.db
```

### Setting Up for a Teammate

Your teammate clones the repo:

```bash
git clone https://github.com/you/my-agent-project.git
cd my-agent-project

# Copy example env and fill in their API key
cp .env.example .env
# Edit .env and add ANTHROPIC_API_KEY

# Build and run
docker-compose up -d

# They're now working in the identical environment
```

No install docs. No setup steps. The Dockerfile and Compose file are the documentation.

## Workflow: Development with Containers as Source

### During Development

When you're actively working:

```bash
# Start containers in the background
docker-compose up -d

# Work inside the agent container
docker-compose exec agent bash

# Make changes to files (they're mounted via volume)
# Changes are visible both in the container and on your host

# When done, stop containers
docker-compose down
```

Your code is in git. Your environment is defined by Compose. When you commit your code changes, the environment definition goes with them.

### When Environment Changes

If you need a new Python package:

```bash
# Inside the container (or on your host)
pip install new-package

# Update requirements.txt
pip freeze > requirements.txt

# Commit both changes
git add requirements.txt src/
git commit -m "Add new-package dependency"
```

Next time anyone clones the repo and builds, they get the new dependency. The Dockerfile layer cache ensures they don't re-download everything.

### When Database Schema Changes

Edit `db/init.sql` to add new tables:

```sql
-- db/init.sql
CREATE TABLE agents (
  id SERIAL PRIMARY KEY,
  name TEXT NOT NULL,
  status TEXT DEFAULT 'idle'
);

CREATE TABLE tasks (
  id SERIAL PRIMARY KEY,
  agent_id INTEGER REFERENCES agents(id),
  description TEXT,
  status TEXT DEFAULT 'pending'
);
```

Commit it:

```bash
git add db/init.sql
git commit -m "Add tasks table for job tracking"
```

Next time the database container starts (fresh `docker-compose up`), it runs the init script. Your schema is version-controlled.

## OS-Specific Workflow

### Windows 11

=== "Podman"

    ```powershell
    # Clone the repo
    git clone https://github.com/you/my-agent-project.git
    cd my-agent-project
    
    # Set your API key
    cp .env.example .env
    # Edit .env with Notepad and add ANTHROPIC_API_KEY
    
    # Build and start
    podman-compose up -d
    
    # Work inside the container
    podman-compose exec agent pwsh
    ```

=== "Docker"

    ```powershell
    # Clone the repo
    git clone https://github.com/you/my-agent-project.git
    cd my-agent-project
    
    # Set your API key
    cp .env.example .env
    # Edit .env with Notepad and add ANTHROPIC_API_KEY
    
    # Build and start
    docker-compose up -d
    
    # Work inside the container
    docker-compose exec agent bash
    ```

### Linux & macOS

=== "Podman"

    ```bash
    # Clone the repo
    git clone https://github.com/you/my-agent-project.git
    cd my-agent-project
    
    # Set your API key
    cp .env.example .env
    # Edit .env with your editor and add ANTHROPIC_API_KEY
    
    # Build and start
    podman-compose up -d
    
    # Work inside the container
    podman-compose exec agent bash
    ```

=== "Docker"

    ```bash
    # Clone the repo
    git clone https://github.com/you/my-agent-project.git
    cd my-agent-project
    
    # Set your API key
    cp .env.example .env
    # Edit .env with your editor and add ANTHROPIC_API_KEY
    
    # Build and start
    docker-compose up -d
    
    # Work inside the container
    docker-compose exec agent bash
    ```

## Key Principles

### 1. Everything in Dockerfile/Compose (Except Secrets)

- System dependencies → Dockerfile
- Python/Node/Ruby packages → requirements.txt → Dockerfile
- Service configuration → docker-compose.yml
- Secrets (API keys) → `.env` (in .gitignore)

**Result:** Anyone with the repo can rebuild the environment. No missing steps.

### 2. Never Commit Secrets

Use `.env.example` to show what variables are needed. Use `.gitignore` to prevent `.env` from being committed:

```bash
# Correct
.env           # Actual secrets, not committed
.env.example   # Template, committed

# Wrong
# Never do this:
ANTHROPIC_API_KEY=sk-...  # in Dockerfile, Compose, or source files
```

### 3. Volume Mounts for Development

Mount your source code as a volume. Changes on your host are visible in the container immediately:

```yaml
services:
  agent:
    volumes:
      - .:/workspace  # Entire repo mounted
```

This way you edit with your local IDE, but run inside the container.

### 4. Data Volumes for Persistence

Keep data (databases, uploads, logs) separate from code. Use named volumes:

```yaml
volumes:
  postgres_data:
  agent_logs:
```

Data survives container restarts. Code is ephemeral (rebuilt from git).

## Real-World Example: Sharing a Complete Project

You've built an agent project. You want to share it with a colleague.

**Setup (you, day 1):**
- Write Dockerfile defining the agent environment
- Write docker-compose.yml with agent + PostgreSQL
- Commit db/init.sql with schema
- Create .env.example with required variables
- Push to GitHub

**Your colleague (day 2):**
- `git clone <your-repo>`
- `cp .env.example .env` and fill in their API key
- `docker-compose up -d`
- `docker-compose exec agent bash`
- Working in the identical environment, 3 commands

No email: "You need to install...". No Slack back-and-forth. The repo is self-contained.

## Keeping It in Sync

Over time, you or your team makes changes:

- **Colleague adds a Python package** → Updates requirements.txt → Commits
- **You change the database schema** → Updates db/init.sql → Commits
- **Someone updates PostgreSQL version** → Changes docker-compose.yml → Commits

When anyone pulls these changes, their next `docker-compose build` or restart picks up the new environment definition.

**This is why git is source of truth:** Your entire reproducible environment is version-controlled alongside your code.

## What's Next?

You've mastered:
- Containerizing environments
- Multi-container setups with Compose
- Using git to version-control infrastructure
- Sharing reproducible environments with teams

The environment is defined, but what does your agent actually *do*? That's application-specific. But now your application runs in a clean, reproducible, shareable environment.

---

**Remember:** Container as Source of Truth means your git repo is sufficient. No external setup docs, no "install this manually" steps. Clone, build, and you're working in the exact same environment.
