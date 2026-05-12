# FAQ

Common questions about the course and containerization.

## Course

**Q: What if I don't know what Docker/Podman is?**
A: Start with Module 1. We explain containerization from first principles.

**Q: How long does the course take?**
A: Core modules take ~60-90 minutes. Deep-dives add another 30 minutes.

**Q: Can I use Podman instead of Docker?**
A: Yes! Commands are identical. Choose whichever you prefer.

**Q: Do I need a GPU?**
A: No, but GPU support is integrated throughout for those who have one.

## Docker/Podman

**Q: What if a container runs out of memory?**
A: Containers can use host memory. Use `--memory 2g` to limit.

**Q: How do I remove all containers?**
A: 
```bash
docker container prune  # Removes stopped containers
```

**Q: Can I access the internet from inside a container?**
A: Yes, by default containers have network access.

**Q: How do I debug a failing container?**
A: See [Troubleshooting](troubleshooting.md).

## LLM Integration

**Q: Can I use a different cloud LLM?**
A: Yes, the setup works with OpenAI, Anthropic, or any API. Just change the endpoint.

**Q: Does Ollama work on MacBook M1/M2?**
A: Yes, native ARM support. Performance is great.

**Q: How much disk space do local models need?**
A: 4-30 GB depending on model size. Mistral needs ~5 GB.

---

Can't find your question? Check [Troubleshooting](troubleshooting.md) or open an issue on GitHub.
