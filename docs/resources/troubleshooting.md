# Troubleshooting

Solutions for common problems.

## Installation

### Docker daemon not running (Linux)

```bash
# Start Docker daemon
sudo systemctl start docker

# Enable on boot
sudo systemctl enable docker
```

### Podman permission denied (Linux)

```bash
# Run rootless
podman system migrate

# Or give user Docker group permission
sudo usermod -aG docker $USER
newgrp docker
```

### Docker Desktop not starting (macOS)

- Restart Docker: Applications → Docker → Quit and reopen
- Check that Colima is running: `colima status`
- Restart Colima: `colima stop && colima start`

## Containers

### Port already in use

If you see `port is already in use`:

=== "Windows (PowerShell)"

    ```powershell
    # Find what's using the port
    netstat -ano | findstr :8000
    
    # Kill the process (replace PID)
    taskkill /PID <PID> /F
    ```

=== "Linux & macOS (Bash)"

    ```bash
    # Find what's using the port
    lsof -i :8000
    
    # Kill the process
    kill -9 <PID>
    ```

### Container exits immediately

```bash
# Check logs
docker logs container-name

# Run with interactive terminal to see the error
docker run -it image-name bash
```

### No space left on device

```bash
# Clean up unused images, containers, volumes
docker system prune -a --volumes
```

## LLM Integration

### Can't connect to Ollama from agent container

```bash
# Test connectivity
docker-compose exec agent curl http://ollama:11434/api/tags

# Check Ollama is running
docker-compose logs ollama
```

### GPU not detected

```bash
# Check NVIDIA drivers
nvidia-smi

# Verify Docker GPU support
docker run --gpus all nvidia/cuda:12.0-runtime nvidia-smi
```

### Local LLM too slow

- Ensure GPU is being used: `nvidia-smi` (should show memory usage)
- Model size matters: Mistral (7B) is faster than Llama2 (13B)
- CPU-only is normal to be slow; this is expected

---

## Getting Help

1. Check the relevant module
2. Check [FAQ](faq.md)
3. Check this page
4. Open an issue on GitHub with:
   - OS and version
   - Docker/Podman version
   - What you were trying to do
   - Full error message
