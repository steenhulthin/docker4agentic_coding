# Course Examples

This directory contains practical, runnable examples for the Docker & Podman course.

## Structure

Each example is a self-contained directory with:
- `Dockerfile` or `docker-compose.yml` - Container configuration
- `README.md` - Instructions and explanation
- Application source code (if applicable)

## Examples

### Basic App
A simple web application in a container to understand Docker basics.

```bash
cd basic-app
docker build -t my-app .
docker run -p 8000:8000 my-app
```

### Multi-Container
An example using Docker Compose to run multiple related containers.

```bash
cd multi-container
docker-compose up
```

### Development Workflows
Real-world examples of using containers for local development.

## Running Examples

All examples work with both Docker and Podman:

```bash
# With Docker
docker build -t example .
docker run example

# With Podman (identical)
podman build -t example .
podman run example
```

## Adding New Examples

1. Create a new directory in `examples/`
2. Add Dockerfile or docker-compose.yml
3. Create a README.md explaining the example
4. Test that it runs successfully
5. Link to the example from the relevant course module

---

**Note:** All examples should be tested to ensure they run without errors.
