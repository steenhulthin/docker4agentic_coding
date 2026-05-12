# Docker & Podman for Agent Harnesses

A practical course on containerizing AI agent harnesses (Claude Code, Open Code) with Docker or Podman, connecting them to cloud LLMs or local models like Ollama.

## Quick Start

### Prerequisites

- Python 3.8+ (for MkDocs)
- Docker or Podman installed
- Terminal/command line comfort

### Build and Serve the Course Locally

```bash
# Install dependencies from requirements.txt
pip install -r requirements.txt

# Serve locally
mkdocs serve

# Site will be at: http://localhost:8000
```

### Build Static HTML

```bash
# Install dependencies (if not already done)
pip install -r requirements.txt

# Build the static site
mkdocs build

# Output in: site/
# These are static HTML files ready to serve anywhere
```

## Course Structure

### Core Modules (6 modules, ~60-90 minutes)

1. **Getting Started** - Installation and your first container
2. **Fundamentals** - Images, layers, registries
3. **Custom Images** - Writing Dockerfiles
4. **Networking** - Docker Compose and multi-container setup
5. **Agent Setup** - Containerizing Claude Code or Open Code
6. **LLM Integration** - Cloud APIs and local Ollama with optional GPU

### Optional Deep-Dives

- **Databases in Containers** - PostgreSQL, MongoDB examples
- **VCS & Container Setup** - Git workflows for reproducible environments

### Resources

- **Examples** - Working code for all modules
- **FAQ** - Common questions
- **Troubleshooting** - Solutions for common issues

## Project Structure

```
.
├── docs/                          # MkDocs source
│   ├── mkdocs.yml                 # Configuration
│   ├── index.md                   # Home page
│   ├── courses/                   # Course modules
│   │   ├── 01-getting-started.md
│   │   ├── 02-fundamentals.md
│   │   ├── 03-custom-images.md
│   │   ├── 04-networking.md
│   │   ├── 05-agent-setup.md
│   │   ├── 06-llm-integration.md
│   │   └── deep-dives/
│   ├── resources/                 # Additional pages
│   ├── assets/                    # Images, examples
│   └── ...
├── examples/                      # Runnable example code
│   ├── basic-container/
│   ├── claude-code-agent/
│   ├── open-code-agent/
│   ├── ollama-setup/
│   └── database-example/
├── site/                          # Generated static HTML (build output)
├── CLAUDE.md                      # Project documentation
├── agent.md                       # Agent coordination
├── human_qc.md                    # QC verification checklist
└── README.md                      # This file
```

## Key Features

✅ **OS-Aware** - Commands for Windows 11, Linux (Ubuntu/Debian), macOS  
✅ **GPU-Ready** - NVIDIA GPU support integrated throughout  
✅ **Concise** - 5-10 minute modules, no fluff  
✅ **Practical** - Every concept paired with hands-on examples  
✅ **Agent-Focused** - End goal is a working containerized agent harness  
✅ **Non-Privileged** - Avoids `sudo`/admin escalation where possible  

## Target Audience

- IT professionals with terminal experience
- Developers new to Docker/Podman
- Anyone wanting to containerize AI agent environments
- Teams coordinating development environments

## Content Principles

1. **Concise** - Each section is 5-10 minute reads
2. **OS-Specific** - All commands shown for Windows → Linux → Mac
3. **GPU-Aware** - Examples show both GPU and CPU-only variants
4. **Hands-On** - Every concept paired with a working example
5. **Agent-Focused** - Content aimed at containerizing AI agent harnesses
6. **Non-Privileged** - Avoids `sudo`/admin elevation where possible

## Development Workflow

### Adding Course Content

1. Create Markdown file in `docs/courses/`
2. Add YAML frontmatter (see module examples)
3. Write content with OS callouts
4. Test examples locally
5. Update `mkdocs.yml` if new module
6. Run `mkdocs build` to verify
7. Create PR for review

### Review Checklist

See `human_qc.md` for comprehensive QC verification steps.

## Technologies

- **Site Generator:** MkDocs with Material theme
- **Content:** Markdown
- **Container Runtime:** Docker or Podman (taught interchangeably)
- **GPU Support:** NVIDIA CUDA (integrated, optional)
- **Agent Harnesses:** Claude Code (primary), Open Code (detailed)
- **Local LLM:** Ollama
- **Databases:** PostgreSQL, MongoDB (optional deep-dives)

## Deployment

### Automated Deployment (GitHub Actions)

GitHub Actions workflows automatically build and deploy:

- **`mkdocs-build.yml`** - Builds on push to `main`/`trunk`, deploys to GitHub Pages (main branch only)
- **`validate-build.yml`** - Validates MkDocs build on pull requests

**Setup:**

1. Push this repo to GitHub
2. Go to **Settings → Pages**
3. Set source to **Deploy from a branch**
4. Select branch: **gh-pages**
5. The workflow will automatically create the `gh-pages` branch and deploy

**Customization:**

To use a custom domain, edit `.github/workflows/mkdocs-build.yml`:
```yaml
cname: your-custom-domain.com
```

Then configure your DNS records to point to GitHub Pages.

### Manual Deployment

**GitHub Pages (manual):**
```bash
pip install -r requirements.txt
mkdocs gh-deploy
```

**Any Static Host:**
```bash
pip install -r requirements.txt
mkdocs build
# Copy site/ directory to your web server
```

**Local Development Server:**
```bash
cd site
python -m http.server 8000
# Visit http://localhost:8000
```

## Contributing

This project welcomes contributions! See `agent.md` for collaboration guidelines.

## License

This course material is provided as-is for educational purposes.

---

**Status:** In active development  
**Latest:** All 6 core modules drafted, examples pending  
**Feedback:** Issues and suggestions welcome on GitHub
