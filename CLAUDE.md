# docker4agentic_coding

**Project Goal:** Build a practical course teaching IT-savvy developers to containerize AI agent harnesses (Claude Code, Open Code) with cloud or local LLM backends in Docker/Podman environments.

## Course Vision

Students will learn to create isolated, reproducible containerized environments that:
- Run an AI agent harness (Claude Code, Open Code, etc.) inside the container
- Connect to cloud LLMs (via API) or local models (Ollama in a separate container)
- Optionally leverage NVIDIA GPU hardware for local models
- Keep the host system completely clean and unaffected

**Target Student:** Terminal-comfortable, IT-savvy, zero Docker/Podman experience  
**Delivery:** Static HTML site (MkDocs) for easy offline access and portability

## Course Structure

### Core Modules (8 modules, ~120-150 minutes total)
1. **Getting Started** - Installation, key concepts, your first container
2. **Fundamentals** - Images, registries, layers, how containers work
3. **Custom Images** - Writing Dockerfiles, best practices, optimization
4. **Networking** - Docker Compose, multi-container systems, volumes
5. **Agent Harness Setup** - Running Claude Code or Open Code in a container
6. **LLM Integration** - Cloud APIs and local Ollama setup with optional GPU
7. **Building with Agents** - Capstone: build a static site and a web app using agents
8. **Troubleshooting & Cleanup** - Privileges, debugging, container cleanup, recovery

### Optional Deep-Dives
- **Databases in Containers** - PostgreSQL, MongoDB examples with persistence
- **VCS & Container Setup** - Git workflows for container configuration
- (Future: CI/CD, production patterns, etc.)

## OS & Environment Assumptions

**Callout Order:** Windows → Linux → Mac (Linux/Mac combined where possible)

- **Windows:** Windows 11 + PowerShell (or WSL2 when unavoidable)
- **Linux:** Ubuntu/Debian-like + Bash
- **Mac:** macOS + Bash (or compatible shell)
- **Preference:** Non-privileged commands where possible
- **Student:** Comfortable with terminal/command line

## Technical Stack

- **Static Site Generator:** MkDocs with Material theme
- **Content Format:** Markdown with YAML frontmatter
- **Container Runtime:** Docker or Podman (taught interchangeably)
- **GPU Support:** NVIDIA (integrated throughout, both with/without)
- **Agent Harnesses:** Primary focus on Claude Code, detailed coverage of Open Code
- **Local LLM:** Ollama in separate container (networking example)

## Architecture Pattern

```
Host Machine
├── Container: Agent Harness (Claude Code / Open Code)
│   ├── Project workspace
│   ├── Agent runtime
│   └── Development tools
├── Container: Ollama (optional, for local LLM)
│   └── Local model (e.g., llama2, mistral)
└── (Databases, other services as needed in separate containers)

Networking: Containers communicate via Docker/Podman networks
GPU: --gpus all flag integrated in examples (with CPU-only alternatives)
```

## Project Structure

```
.
├── docs/                          # MkDocs source (builds to static HTML)
│   ├── mkdocs.yml                 # MkDocs configuration
│   ├── index.md                   # Home page
│   ├── assets/
│   │   ├── images/                # Screenshots, diagrams
│   │   └── examples/              # Example files, Dockerfiles
│   └── courses/
│       ├── 01-getting-started.md
│       ├── 02-fundamentals.md
│       ├── 03-custom-images.md
│       ├── 04-networking.md
│       ├── 05-agent-setup.md
│       ├── 06-llm-integration.md
│       └── deep-dives/
│           ├── databases.md
│           └── vcs-setup.md
├── examples/                      # Runnable examples
│   ├── basic-container/
│   ├── claude-code-agent/
│   ├── open-code-agent/
│   ├── ollama-setup/
│   └── database-example/
├── site/                          # Generated static HTML (build output)
├── CLAUDE.md                      # This file
├── agent.md                       # Agent coordination guide
├── human_qc.md                    # Human QC verification steps
└── README.md                      # Quick start & setup
```

## Key Content Principles

1. **Concise & Practical** - No fluff, each section ~5-10 min read
2. **OS-Aware** - All commands shown for Windows/Linux/Mac with minimal divergence
3. **GPU-Aware** - Examples show both `--gpus all` and CPU-only variants
4. **Hands-On** - Every concept paired with a runnable example
5. **Agent-Focused** - End goal is containerized AI agent environment, not generic Docker knowledge
6. **Non-Privileged** - Avoid `sudo` / `admin` elevation where possible

## Build & Deployment

```bash
# Local development
pip install mkdocs mkdocs-material
mkdocs serve

# Build static site
mkdocs build
# Output: site/ directory with static HTML

# Deploy
# Push site/ to GitHub Pages or serve as static files
```

## Definition of Done (per module)

- [ ] Content written in Markdown with OS callouts
- [ ] All commands tested on Windows/Linux/Mac
- [ ] Example code works and is linked from module
- [ ] MkDocs builds without warnings
- [ ] Cross-references validated
- [ ] Human QC checklist completed (if applicable)
- [ ] PR approved and merged

## Dependencies

- Python 3.8+ (for MkDocs)
- Docker or Podman (subject matter)
- Text editor (for course development)
- No external build servers needed
