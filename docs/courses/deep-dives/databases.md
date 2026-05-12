# Deep-Dive: Databases in Containers

Persist agent results and application data using containerized databases.

## PostgreSQL Example

### Docker Compose Setup

```yaml
version: '3'

services:
  app:
    build: .
    environment:
      DATABASE_URL: postgres://user:password@db:5432/mydb
    depends_on:
      - db

  db:
    image: postgres:15-alpine
    environment:
      POSTGRES_USER: user
      POSTGRES_PASSWORD: password
      POSTGRES_DB: mydb
    volumes:
      - postgres_data:/var/lib/postgresql/data
    ports:
      - "5432:5432"

volumes:
  postgres_data:
```

## Backup & Restore

### Backing Up Data

=== "Windows (PowerShell)"

    ```powershell
    docker-compose exec db pg_dump -U user mydb > backup.sql
    ```

=== "Linux & macOS (Bash)"

    ```bash
    docker-compose exec db pg_dump -U user mydb > backup.sql
    ```

### Restoring Data

```bash
docker-compose exec -T db psql -U user mydb < backup.sql
```

## MongoDB Alternative

For document-based data storage:

```yaml
services:
  mongodb:
    image: mongo:7
    environment:
      MONGO_INITDB_ROOT_USERNAME: admin
      MONGO_INITDB_ROOT_PASSWORD: password
    volumes:
      - mongo_data:/data/db
    ports:
      - "27017:27017"

volumes:
  mongo_data:
```

---

**Key Point:** Always use volumes to persist data outside containers.
