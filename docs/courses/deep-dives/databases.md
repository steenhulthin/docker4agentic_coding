# Deep-Dive: Databases in Containers

Use PostgreSQL in a container to persist agent results and application data. This deep-dive focuses on practical workflows: running Postgres, connecting your agent, backing up, and recovering.

## Why Container Databases?

Your agent produces results—chat history, analysis, generated files. You need somewhere to store them that survives container restarts.

Without a database: Agent stops → data vanishes.  
With a database: Agent stops → data persists → restart and continue.

PostgreSQL in a container gives you a self-contained, reproducible database setup.

## PostgreSQL in Docker Compose

The simplest approach: define both your agent and Postgres in Compose.

```yaml
version: '3.8'

services:
  agent:
    build: .
    container_name: my-agent
    volumes:
      - ./workspace:/workspace
    environment:
      - ANTHROPIC_API_KEY=${ANTHROPIC_API_KEY}
      - DATABASE_URL=postgresql://agent:secret@db:5432/agent_db
    depends_on:
      - db
    stdin_open: true
    tty: true

  db:
    image: postgres:15-alpine
    container_name: postgres_db
    environment:
      - POSTGRES_USER=agent
      - POSTGRES_PASSWORD=secret
      - POSTGRES_DB=agent_db
    volumes:
      - postgres_data:/var/lib/postgresql/data
    ports:
      - "5432:5432"

volumes:
  postgres_data:
```

**What this does:**
- `agent` service: your containerized agent harness
- `db` service: PostgreSQL 15 (alpine = small image)
- `environment` in agent: DATABASE_URL tells the agent how to connect
- `depends_on`: ensures Postgres starts before agent
- `postgres_data` volume: persists the database across container restarts
- `ports`: exposes Postgres on localhost:5432 (optional, for debugging)

## Starting and Connecting

### Windows 11

=== "Podman"

    ```powershell
    # Start both services
    podman-compose up -d
    
    # Verify Postgres is running
    podman-compose logs db
    
    # Enter the agent container
    podman-compose exec agent bash
    ```

=== "Docker"

    ```powershell
    docker-compose up -d
    docker-compose logs db
    docker-compose exec agent bash
    ```

### Linux & macOS

=== "Podman"

    ```bash
    # Start both services
    podman-compose up -d
    
    # Verify Postgres is running
    podman-compose logs db
    
    # Enter the agent container
    podman-compose exec agent bash
    ```

=== "Docker"

    ```bash
    docker-compose up -d
    docker-compose logs db
    docker-compose exec agent bash
    ```

Inside the agent container, your code can connect using the DATABASE_URL environment variable:

```python
import os
import psycopg2

db_url = os.environ.get('DATABASE_URL')
conn = psycopg2.connect(db_url)
cursor = conn.cursor()
cursor.execute("CREATE TABLE agent_results (id SERIAL PRIMARY KEY, content TEXT);")
conn.commit()
```

The agent connects to `db:5432` (the Postgres service name inside Compose). No localhost, no IP addresses—just service name.

## Creating Tables and Initial Schema

You can initialize the database with a schema file:

**init.sql:**
```sql
CREATE TABLE IF NOT EXISTS agent_results (
  id SERIAL PRIMARY KEY,
  created_at TIMESTAMP DEFAULT NOW(),
  result_text TEXT,
  metadata JSONB
);

CREATE TABLE IF NOT EXISTS agent_sessions (
  id SERIAL PRIMARY KEY,
  session_name TEXT UNIQUE,
  created_at TIMESTAMP DEFAULT NOW()
);
```

Mount it in Compose:

```yaml
services:
  db:
    image: postgres:15-alpine
    environment:
      - POSTGRES_USER=agent
      - POSTGRES_PASSWORD=secret
      - POSTGRES_DB=agent_db
    volumes:
      - postgres_data:/var/lib/postgresql/data
      - ./init.sql:/docker-entrypoint-initdb.d/init.sql  # Runs on first start
```

Postgres automatically runs scripts in `/docker-entrypoint-initdb.d/` when the database is first created.

## Backing Up Your Data

Data in a volume persists, but what if you need a backup?

### Dump the Database

### Windows 11

=== "Podman"

    ```powershell
    # Backup database to a file
    podman-compose exec db pg_dump -U agent agent_db > backup.sql
    
    # Verify the backup
    type backup.sql | head -20
    ```

=== "Docker"

    ```powershell
    docker-compose exec db pg_dump -U agent agent_db > backup.sql
    type backup.sql | head -20
    ```

### Linux & macOS

=== "Podman"

    ```bash
    # Backup database to a file
    podman-compose exec db pg_dump -U agent agent_db > backup.sql
    
    # Verify the backup
    head -20 backup.sql
    ```

=== "Docker"

    ```bash
    docker-compose exec db pg_dump -U agent agent_db > backup.sql
    head -20 backup.sql
    ```

`pg_dump` exports the entire database (schema + data) to a SQL file. Commit this to git for version control.

### Restore from Backup

If the database gets corrupted or deleted:

### Windows 11

=== "Podman"

    ```powershell
    # Restore from backup
    podman-compose exec -T db psql -U agent agent_db < backup.sql
    ```

=== "Docker"

    ```powershell
    docker-compose exec -T db psql -U agent agent_db < backup.sql
    ```

### Linux & macOS

=== "Podman"

    ```bash
    # Restore from backup
    podman-compose exec -T db psql -U agent agent_db < backup.sql
    ```

=== "Docker"

    ```bash
    docker-compose exec -T db psql -U agent agent_db < backup.sql
    ```

The `-T` flag disables pseudo-terminal mode (needed when piping input). The database is restored to its backed-up state.

## Querying from the Host Machine

You can connect to Postgres directly from your host (useful for inspection, debugging):

### Windows 11

```powershell
# Using psql if you have PostgreSQL client installed
psql -h localhost -U agent -d agent_db -c "SELECT * FROM agent_results;"

# Or use a GUI tool like pgAdmin, DBeaver, etc.
```

### Linux & macOS

```bash
# Using psql
psql -h localhost -U agent -d agent_db -c "SELECT * FROM agent_results;"
```

Password is `secret` (from the Compose file).

## Cleaning Up

When you're done with the database:

### Windows 11

=== "Podman"

    ```powershell
    # Stop containers
    podman-compose down
    
    # Stop and remove volumes (deletes database!)
    podman-compose down -v
    ```

=== "Docker"

    ```powershell
    docker-compose down
    docker-compose down -v
    ```

### Linux & macOS

=== "Podman"

    ```bash
    podman-compose down
    podman-compose down -v
    ```

=== "Docker"

    ```bash
    docker-compose down
    docker-compose down -v
    ```

`down` stops containers. `down -v` also removes volumes (permanent deletion of database).

## Key Takeaways

- **Volumes persist data** across container restarts
- **Compose networking** lets the agent connect via service name (`db:5432`)
- **pg_dump** backs up the entire database to SQL
- **Restore from backup** recovers from failures
- **Host access** lets you inspect data outside the container

Your agent can now store results permanently. Data survives container crashes, restarts, and rebuilds.

---

**Next step:** Build your agent to write results to Postgres. Use the DATABASE_URL environment variable in your code.
