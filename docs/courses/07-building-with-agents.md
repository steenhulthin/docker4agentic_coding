# Module 7: Building with Agentic Coding

You've learned containerization, set up an agent harness, and connected it to LLMs. Now put it all together by building something real.

This module has two projects. Pick one, or do both. The goal is to experience the entire workflow: agent in container → files in your workspace → running the result → seeing it work.

## The Workflow

Here's what you'll do for each project:

1. Start your containerized agent harness from Module 5
2. Use the agent to scaffold/build a project
3. Files appear in your mounted `/workspace` volume
4. Test the result inside the container
5. (Optionally) Access it from your host machine

This demonstrates the power of agentic coding in isolation: your agent has access to LLMs, can create files, install packages, and run code—all without touching your host system.

---

## Project A: Static Website

Build a "Hello Agentic Coding World" static website. The agent scaffolds HTML/CSS, you refine it, you see it in your browser.

### Quick Setup

Start your agent container (from Module 5):

### Windows 11

=== "Podman"

    ```powershell
    # Navigate to your project directory
    cd your-project-directory
    
    # Set API key
    $env:ANTHROPIC_API_KEY = "your-key"
    
    # Run the agent container
    podman run -it --name agent-web `
      -e ANTHROPIC_API_KEY=$env:ANTHROPIC_API_KEY `
      -v C:\Users\YourName\projects:/workspace `
      agent-harness
    ```

=== "Docker"

    ```powershell
    # Navigate to your project directory
    cd your-project-directory
    
    # Set API key
    $env:ANTHROPIC_API_KEY = "your-key"
    
    # Run the agent container
    docker run -it --name agent-web `
      -e ANTHROPIC_API_KEY=$env:ANTHROPIC_API_KEY `
      -v C:\Users\YourName\projects:/workspace `
      agent-harness
    ```

### Linux & macOS

=== "Podman"

    ```bash
    # Navigate to your project directory
    cd your-project-directory
    
    # Set API key
    export ANTHROPIC_API_KEY="your-key"
    
    # Run the agent container
    podman run -it --name agent-web \
      -e ANTHROPIC_API_KEY=$ANTHROPIC_API_KEY \
      -v ~/projects:/workspace \
      agent-harness
    ```

=== "Docker"

    ```bash
    # Navigate to your project directory
    cd your-project-directory
    
    # Set API key
    export ANTHROPIC_API_KEY="your-key"
    
    # Run the agent container
    docker run -it --name agent-web \
      -e ANTHROPIC_API_KEY=$ANTHROPIC_API_KEY \
      -v ~/projects:/workspace \
      agent-harness
    ```

You're now inside the container. Your workspace is mounted at `/workspace`.

### Ask Your Agent to Build the Site

Inside the container, use your agent (Claude Code or Open Code) to scaffold an HTML site:

```bash
# Claude Code example
claude-code "Create a static HTML/CSS website with the title 'Hello Agentic Coding World'. 
Include a header, a welcome section, and a footer. Make it modern and responsive. 
Save the HTML to /workspace/index.html and CSS to /workspace/style.css"
```

The agent will create the files. Check them:

```bash
ls -la /workspace/
cat /workspace/index.html
```

### Serve and Test

Still inside the container, run a simple HTTP server:

```bash
cd /workspace
python3 -m http.server 8000
```

The server is now listening on port 8000 **inside** the container. From your **host machine** (open a new terminal), test it:

### Windows 11

```powershell
curl http://localhost:8000/
```

### Linux & macOS

```bash
curl http://localhost:8000/
```

You should see your HTML. Open a browser on your host:

```
http://localhost:8000/
```

You just built a website using an agent inside a container, and you can access it from your host machine. The container handles everything; your host stays clean.

### Iterate

Edit `index.html` in your `/workspace` directory (on your host machine). Refresh your browser. The changes appear instantly. This is the agent workflow in action: agent creates, you refine, you test—all in isolation.

---

## Project B: Web Application (Todo List)

Build a small web application with a backend. The agent scaffolds Flask code, creates a database, handles the API. You test it.

### Quick Setup

Same container start as Project A (you can use the same one or start a fresh one). The key difference is we'll ask the agent to create a Python web app instead of static HTML.

### Windows 11

=== "Podman"

    ```powershell
    # Navigate to your project directory
    cd your-project-directory
    
    # Set API key
    $env:ANTHROPIC_API_KEY = "your-key"
    
    # Run the agent container
    podman run -it --name agent-app `
      -e ANTHROPIC_API_KEY=$env:ANTHROPIC_API_KEY `
      -v C:\Users\YourName\projects:/workspace `
      agent-harness
    ```

=== "Docker"

    ```powershell
    # Navigate to your project directory
    cd your-project-directory
    
    # Set API key
    $env:ANTHROPIC_API_KEY = "your-key"
    
    # Run the agent container
    docker run -it --name agent-app `
      -e ANTHROPIC_API_KEY=$env:ANTHROPIC_API_KEY `
      -v C:\Users\YourName\projects:/workspace `
      agent-harness
    ```

### Linux & macOS

=== "Podman"

    ```bash
    # Navigate to your project directory
    cd your-project-directory
    
    # Set API key
    export ANTHROPIC_API_KEY="your-key"
    
    # Run the agent container
    podman run -it --name agent-app \
      -e ANTHROPIC_API_KEY=$ANTHROPIC_API_KEY \
      -v ~/projects:/workspace \
      agent-harness
    ```

=== "Docker"

    ```bash
    # Navigate to your project directory
    cd your-project-directory
    
    # Set API key
    export ANTHROPIC_API_KEY="your-key"
    
    # Run the agent container
    docker run -it --name agent-app \
      -e ANTHROPIC_API_KEY=$ANTHROPIC_API_KEY \
      -v ~/projects:/workspace \
      agent-harness
    ```

### Ask the Agent to Build a Todo App

Inside the container, ask the agent to scaffold a Flask todo application:

```bash
# Claude Code example
claude-code "Create a Python Flask todo list application with:
- A simple HTML interface (show todo list, add todo form)
- A Flask backend with routes: GET /todos (list), POST /todos (add), DELETE /todos/<id>
- In-memory storage (Python list, no database yet)
- Save to /workspace/app.py and /workspace/templates/index.html
- Include requirements.txt with dependencies"
```

The agent creates the structure. Verify:

```bash
ls -la /workspace/
cat /workspace/app.py
cat /workspace/requirements.txt
```

### Install and Run

Inside the container:

```bash
cd /workspace

# Install dependencies
pip install -r requirements.txt

# Run the Flask app
python app.py
```

Flask starts on port 5000. From your **host machine**, open a browser:

```
http://localhost:5000/
```

You can add, view, and delete todos. Everything is running inside the container.

### What Just Happened

You asked an agent (inside a container) to build a web app. It created:
- HTML templates
- Python backend logic
- API endpoints
- A working application

All in isolated containers. You tested it from your host machine. Your host system has no Flask, no Python app, no dependencies installed—just the container running.

### Extend It

Ask the agent to add features:

```bash
claude-code "Add a SQLite database to persist todos even after the app restarts. 
Update /workspace/app.py to use SQLAlchemy. 
Migrations aren't needed for this demo."
```

The agent refactors the code. Stop the Flask app (Ctrl+C), run it again, and your todos persist.

---

## What You Just Demonstrated

You've shown the complete agentic coding workflow:

1. **Containerized Environment** - Everything runs in isolation (from Modules 1-5)
2. **Agent Scaffolding** - Claude Code or Open Code builds the initial structure
3. **File Persistence** - Files appear in your workspace volume, accessible from host
4. **Iterative Development** - Agent refines, you test, agent extends
5. **Zero Host Pollution** - Your machine has no Flask, no dependencies, no app code (just in `/workspace`)

This scales to any project: Python apps, Node servers, databases, multi-container systems. The agent handles boilerplate, you focus on logic. Everything stays containerized.

---

## Next Steps

- **Extend one of these projects** - Add features, refactor, optimize
- **Build your own** - Use the same workflow for any idea
- **Explore Deep-Dives** - Add databases (Module 4 + databases deep-dive), version control, GUIs

---

## Troubleshooting

**Agent not found (Claude Code / Open Code command not found)?**
- Verify it's installed in your container (check the Dockerfile from Module 5)
- Agent harness containers need the agent CLI tools pre-installed

**Port already in use (port 8000 or 5000)?**
- See [Troubleshooting](../resources/troubleshooting.md) for instructions to find and stop the process

**Files not appearing in /workspace?**
- Verify the volume mount: `-v C:\path\to\workspace:/workspace`
- Check permissions on your host machine's workspace directory

**Can't access localhost:8000 from host?**
- Ensure you used `-p 8000:8000` or `-p 5000:5000` for port mapping
- Windows: ensure the Podman/Docker port forwarding is enabled

---

## You Did It

You went from zero containers to building real applications using agents—all in isolation, all reproducible, all without cluttering your machine.

That's agentic containerization. That's the future of development.

Now go build something.
