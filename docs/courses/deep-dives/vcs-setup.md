# Deep-Dive: VCS & Container Setup

Manage Docker/Compose configuration with Git for reproducible team environments.

## Repository Structure

```
project/
├── docker-compose.yml
├── Dockerfile
├── .dockerignore
├── .env.example
├── src/
├── docs/
└── README.md
```

## Git Workflow

### 1. Version Control

Always commit `docker-compose.yml` and `Dockerfile`:

```bash
git add docker-compose.yml Dockerfile .dockerignore
git commit -m "Add containerization setup"
```

### 2. Secrets Management

Never commit `.env` with real secrets:

```bash
# Commit example without values
git add .env.example
git commit -m "Add env template"

# Ignore the real one
echo ".env" >> .gitignore
echo ".env.local" >> .gitignore
```

### 3. Team Setup

Team members:

```bash
git clone <repo>
cp .env.example .env
# Edit .env with their own API keys
docker-compose up
```

## CI/CD Integration

Build and test containers automatically:

```yaml
# .github/workflows/docker.yml
name: Docker Build

on: [push]

jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      - uses: docker/build-push-action@v2
        with:
          context: .
          push: false
```

---

**Best Practice:** Git manages configuration, but never store secrets in version control.
