# Module 8: Troubleshooting & Cleanup

Sometimes containers don't behave. Maybe you need special privileges. Maybe something went wrong and you need to start fresh. This module covers the practical reality of running containers: debugging, cleanup, and recovery.

## When You Need Privileges (And When You Don't)

Most containers run unprivileged (safer). But sometimes you need special permissions—accessing hardware, running services, mounting filesystems. Here's how to handle it.

### Common Privilege Issues

**Scenario 1: Container needs to access Docker/Podman daemon**
- Your app needs to build images or manage containers
- Solution: Mount the daemon socket (safer than `--privileged`)

**Scenario 2: Container needs to access USB, GPU, or special device**
- Your app needs hardware access
- Solution: Use `--device` (safer than `--privileged`)

**Scenario 3: Container needs to run system services (rare)**
- You're running a full system or multiple services
- Solution: `--privileged` (use sparingly, understand the risks)

### Safe Privilege Escalation Patterns

**NEVER use `--privileged` for security-sensitive applications.** It disables most container isolation. But sometimes you need it. Here's how to do it safely:

#### Windows 11

=== "Podman"

    ```powershell
    # Access Docker daemon (safe - only mounts the socket)
    podman run -it \
      -v /run/podman/podman.sock:/var/run/docker.sock \
      -e DOCKER_HOST=unix:///var/run/docker.sock \
      agent-harness
    
    # Access a specific device (e.g., GPU)
    podman run -it \
      --device=/dev/nvidia0 \
      agent-harness
    
    # LAST RESORT: Full privilege (dangerous!)
    podman run -it --privileged agent-harness
    ```

=== "Docker"

    ```powershell
    # Access Docker daemon (safe - only mounts the socket)
    docker run -it \
      -v /var/run/docker.sock:/var/run/docker.sock \
      agent-harness
    
    # Access a specific device (e.g., GPU)
    docker run -it \
      --device=/dev/nvidia0 \
      agent-harness
    
    # LAST RESORT: Full privilege (dangerous!)
    docker run -it --privileged agent-harness
    ```

#### Linux & macOS

=== "Podman"

    ```bash
    # Access Podman daemon (safe - only mounts the socket)
    podman run -it \
      -v /run/podman/podman.sock:/var/run/docker.sock \
      -e DOCKER_HOST=unix:///var/run/docker.sock \
      agent-harness
    
    # Access a specific device (e.g., GPU)
    podman run -it \
      --device=/dev/nvidia0 \
      agent-harness
    
    # LAST RESORT: Full privilege (dangerous!)
    podman run -it --privileged agent-harness
    ```

=== "Docker"

    ```bash
    # Access Docker daemon (safe - only mounts the socket)
    docker run -it \
      -v /var/run/docker.sock:/var/run/docker.sock \
      agent-harness
    
    # Access a specific device (e.g., GPU)
    docker run -it \
      --device=/dev/nvidia0 \
      agent-harness
    
    # LAST RESORT: Full privilege (dangerous!)
    docker run -it --privileged agent-harness
    ```

### Understanding `--privileged`

`--privileged` gives the container nearly all capabilities of the host. It:
- Disables AppArmor/SELinux restrictions
- Gives access to all devices
- Allows kernel module loading
- Bypasses most isolation features

**Only use if you absolutely must.** Prefer:
1. `--device=/dev/xyz` for specific hardware
2. `-v /socket:/socket` for daemon access
3. `--cap-add=SPECIFIC_CAP` for targeted capabilities (advanced)

---

## Debugging Containers That Won't Start

Your container exits immediately or seems stuck. What do you do?

### Check the Logs

#### Windows 11

=== "Podman"

    ```powershell
    # See what the container printed before exiting
    podman logs container-name
    
    # Follow logs in real-time (if still running)
    podman logs -f container-name
    
    # See the last 50 lines
    podman logs --tail 50 container-name
    ```

=== "Docker"

    ```powershell
    # See what the container printed before exiting
    docker logs container-name
    
    # Follow logs in real-time (if still running)
    docker logs -f container-name
    
    # See the last 50 lines
    docker logs --tail 50 container-name
    ```

#### Linux & macOS

=== "Podman"

    ```bash
    # See what the container printed before exiting
    podman logs container-name
    
    # Follow logs in real-time (if still running)
    podman logs -f container-name
    
    # See the last 50 lines
    podman logs --tail 50 container-name
    ```

=== "Docker"

    ```bash
    # See what the container printed before exiting
    docker logs container-name
    
    # Follow logs in real-time (if still running)
    docker logs -f container-name
    
    # See the last 50 lines
    docker logs --tail 50 container-name
    ```

### Run Interactively to See Errors

If logs don't help, start a shell and see the error happen:

#### Windows 11

=== "Podman"

    ```powershell
    # Start an interactive shell instead of the default command
    podman run -it image-name /bin/bash
    ```

=== "Docker"

    ```powershell
    docker run -it image-name /bin/bash
    ```

#### Linux & macOS

=== "Podman"

    ```bash
    # Start an interactive shell instead of the default command
    podman run -it image-name /bin/bash
    ```

=== "Docker"

    ```bash
    docker run -it image-name /bin/bash
    ```

Now try running the failing command manually. You'll see the actual error.

### Common Issues and Fixes

**"Command not found"**
- The command isn't in the image. Check the Dockerfile or install it inside the container.

**"Port already in use"**
- Another container (or service on host) is using that port. Stop it or use a different port.

**"Permission denied"**
- File permissions inside the container. Or you need elevated privileges (see above).

**"Out of memory"**
- Container is using too much RAM. Increase with `--memory 4g` or check for memory leaks.

**"Connection refused"**
- Container trying to connect to localhost. Inside containers, `localhost` means the container itself, not the host. Use the service name (Compose) or the host's actual IP.

---

## Cleaning Up: Removing Stuck and Rogue Containers

Containers hang, crash, or misbehave. You need to clean up and start fresh.

### List All Containers (Running and Stopped)

#### Windows 11

=== "Podman"

    ```powershell
    podman ps -a
    ```

=== "Docker"

    ```powershell
    docker ps -a
    ```

#### Linux & macOS

=== "Podman"

    ```bash
    podman ps -a
    ```

=== "Docker"

    ```bash
    docker ps -a
    ```

You'll see all containers, their status, and IDs.

### Stop a Running Container

#### Windows 11

=== "Podman"

    ```powershell
    # Gracefully stop (sends SIGTERM, waits 10 seconds)
    podman stop container-name
    
    # Force stop (sends SIGKILL immediately)
    podman kill container-name
    ```

=== "Docker"

    ```powershell
    docker stop container-name
    docker kill container-name
    ```

#### Linux & macOS

=== "Podman"

    ```bash
    # Gracefully stop (sends SIGTERM, waits 10 seconds)
    podman stop container-name
    
    # Force stop (sends SIGKILL immediately)
    podman kill container-name
    ```

=== "Docker"

    ```bash
    docker stop container-name
    docker kill container-name
    ```

### Remove a Container

#### Windows 11

=== "Podman"

    ```powershell
    # Remove a stopped container
    podman rm container-name
    
    # Remove a running container (force)
    podman rm -f container-name
    
    # Remove all stopped containers
    podman container prune
    ```

=== "Docker"

    ```powershell
    docker rm container-name
    docker rm -f container-name
    docker container prune
    ```

#### Linux & macOS

=== "Podman"

    ```bash
    # Remove a stopped container
    podman rm container-name
    
    # Remove a running container (force)
    podman rm -f container-name
    
    # Remove all stopped containers
    podman container prune
    ```

=== "Docker"

    ```bash
    docker rm container-name
    docker rm -f container-name
    docker container prune
    ```

---

## The Nuclear Option: Delete and Start Fresh

Sometimes the best solution is to nuke the container and start over. This is fine—containers are meant to be disposable.

### Delete Everything and Reclaim Space

**Warning:** This is destructive. Make sure you don't need the data inside.

#### Windows 11

=== "Podman"

    ```powershell
    # Remove ALL stopped containers
    podman container prune -f
    
    # Remove ALL unused images
    podman image prune -a -f
    
    # Remove ALL unused volumes (careful—data loss!)
    podman volume prune -f
    ```

=== "Docker"

    ```powershell
    docker container prune -f
    docker image prune -a -f
    docker volume prune -f
    ```

#### Linux & macOS

=== "Podman"

    ```bash
    # Remove ALL stopped containers
    podman container prune -f
    
    # Remove ALL unused images
    podman image prune -a -f
    
    # Remove ALL unused volumes (careful—data loss!)
    podman volume prune -f
    ```

=== "Docker"

    ```bash
    docker container prune -f
    docker image prune -a -f
    docker volume prune -f
    ```

### When to Delete and Restart

**Delete the container if:**
- It's stuck and won't respond
- You're testing and built the image wrong (just rebuild)
- You've lost track of what's inside it
- It's using resources you need elsewhere
- You want a fresh start

**Don't delete if:**
- There's data inside you need (use `podman cp` to extract files first)
- It's in production (migrate data first)

**Pro tip:** If you're experimenting, use `--rm` when running:

#### Windows 11

```powershell
podman run --rm -it agent-harness
```

#### Linux & macOS

```bash
podman run --rm -it agent-harness
```

The `--rm` flag automatically deletes the container when it exits. Great for testing.

---

## Recovery Workflow: When Things Go Wrong

1. **Check logs** - `podman logs container-name`
2. **Run interactively** - `podman run -it image-name /bin/bash`
3. **Fix the issue** - Debug the problem, modify your Dockerfile or code
4. **Stop the broken container** - `podman stop container-name`
5. **Remove it** - `podman rm container-name`
6. **Rebuild and restart** - `podman build` → `podman run`

If it's still broken, go nuclear:

7. **Delete everything** - `podman container prune -f && podman image prune -a -f`
8. **Start fresh** - Build from scratch, you're cleaner this time

---

## Summary: Safe Privilege & Container Cleanup

**Privileges:**
- Avoid `--privileged` for security-sensitive work
- Use `--device` for hardware, `-v socket` for daemon access
- Understand the risks

**Debugging:**
- Logs are your friend: `podman logs`
- Run interactively to see errors: `podman run -it image bash`
- Check common issues (port conflicts, permissions, etc.)

**Cleanup:**
- `podman ps -a` - list all containers
- `podman rm container` - delete containers
- `podman container prune -f` - nuke all stopped containers
- Use `--rm` for throwaway containers
- Delete and restart when stuck - containers are disposable

**Remember:** If you're unsure, delete and start over. No harm done.

---

**You're now equipped to handle real-world container problems. Go forth and containerize.**
