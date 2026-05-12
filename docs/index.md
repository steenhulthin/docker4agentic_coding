# Docker & Podman for Agent Harnesses

Learn to containerize AI agent harnesses (Claude Code, Open Code) with Docker or Podman, connecting them to cloud LLMs or local models like Ollama.

## What You'll Build

By the end of this course, you'll have:

- A containerized agent harness environment
- Claude Code or Open Code running inside a container
- Connection to a cloud LLM (e.g., OpenAI API) OR a local model (Ollama)
- Optional GPU support for faster local inference
- A clean host system (no installation clutter)

## Why Containerization?

Traditional development environments lead to:
- **Dependency conflicts** between projects
- **System clutter** from multiple tool versions
- **Team inconsistency** (works on my machine...)
- **Host pollution** that's hard to clean up

Containerization solves all of these by isolating your entire environment inside a container.

## Who Is This For?

- **Developers** comfortable with the terminal/command line
- **IT professionals** with no Docker/Podman experience
- **Anyone** interested in reproducible, isolated environments
- **AI/ML engineers** wanting to containerize agent environments

## Course Overview

### Core Modules (8 modules, ~120-150 minutes)

1. **Getting Started** - Installation and your first container
2. **Fundamentals** - Images, containers, and how they work
3. **Custom Images** - Building Dockerfiles for your applications
4. **Networking** - Containers talking to each other, Docker Compose
5. **Agent Setup** - Running Claude Code or Open Code in a container
6. **LLM Integration** - Cloud APIs and local Ollama with optional GPU
7. **Building with Agents** - Capstone: build real projects using containerized agents
8. **Troubleshooting & Cleanup** - Privileges, debugging, recovery, and container cleanup

### Optional Deep-Dives

- **Databases in Containers** - Persist data with PostgreSQL, MongoDB
- **VCS & Container Setup** - Git workflows for container configuration
- **GUI in Containers** - Run graphical applications in containers

## Getting Started

Start with **Module 1: Getting Started** and work through the modules in order. Each module includes:
- Clear explanations (5-10 minute reads)
- OS-specific callouts (Windows → Linux → Mac)
- Hands-on examples
- Links to runnable code

All examples work on **Windows 11**, **Ubuntu/Debian Linux**, and **macOS** (both Intel and Apple Silicon).

## Prerequisites

- Basic terminal/command line knowledge (you should be comfortable with typing `ls`, `cd`, etc.)
- Computer with 8GB+ RAM (4GB minimum, but tight)
- Docker or Podman installed (Module 1 covers this)
- Text editor (VS Code, Sublime, etc.)

## Key Features

✅ **Terminal-First** - Designed for command-line comfort  
✅ **OS-Aware** - All commands shown for Windows, Linux, and Mac  
✅ **GPU-Ready** - Examples include optional NVIDIA GPU support  
✅ **Agent-Focused** - End goal is a working containerized agent harness  
✅ **Non-Privileged** - Avoids `sudo`/admin elevation where possible  

## Quick Links

- [Module 1: Getting Started](courses/01-getting-started.md)
- [Examples](resources/examples.md)
- [FAQ](resources/faq.md)
- [Troubleshooting](resources/troubleshooting.md)

---

**Ready?** → Start with [Module 1: Getting Started](courses/01-getting-started.md)

**Questions?** → Check [FAQ](resources/faq.md) or [Troubleshooting](resources/troubleshooting.md)

**Feedback?** → This course is in active development. Issues and feedback are welcome!
