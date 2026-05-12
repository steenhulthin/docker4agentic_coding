# docker4agentic_coding

**Project Goal:** Build a comprehensive GitHub Pages course site teaching Docker and Podman for isolated development environments that don't affect the host system.

## Project Overview

This project produces an educational website hosted on GitHub Pages that teaches developers how to use Docker and Podman to create isolated, reproducible development environments. The course emphasizes containerization as a way to keep the host machine clean and prevent dependency conflicts.

## Key Objectives

- Create engaging, practical course content on Docker/Podman fundamentals
- Provide hands-on examples and exercises
- Build a clean, navigable GitHub Pages site
- Cover both Docker and Podman with emphasis on their differences and use cases
- Include real-world workflows and best practices

## Project Structure

```
.
├── docs/                 # GitHub Pages source (Jekyll-based)
│   ├── _config.yml
│   ├── index.md
│   ├── assets/
│   ├── _layouts/
│   └── courses/
│       ├── 01-getting-started/
│       ├── 02-docker-basics/
│       ├── 03-containers-and-images/
│       ├── 04-networking-and-volumes/
│       └── 05-podman-and-docker-compare/
├── examples/             # Practical code examples
│   ├── basic-app/
│   ├── multi-container/
│   └── development-workflows/
├── README.md
├── CLAUDE.md
└── agent.md
```

## Tech Stack

- **Static Site Generator:** Jekyll (GitHub Pages native)
- **Markup:** Markdown + YAML frontmatter
- **Hosting:** GitHub Pages
- **Topics:** Docker, Podman, containerization, development workflows

## Content Areas

1. **Getting Started** - Installing Docker/Podman, basic concepts
2. **Docker Basics** - Images, containers, Dockerfile
3. **Containers & Images** - Building, pulling, pushing, managing
4. **Networking & Volumes** - Data persistence, multi-container networks
5. **Podman & Comparison** - Podman specifics, Docker vs Podman trade-offs
6. **Real-world Workflows** - Common patterns, CI/CD, local development

## Development Workflow

1. Content is written in Markdown files in the `docs/courses/` directory
2. Jekyll processes them into a static site
3. GitHub Pages automatically publishes from the `docs/` directory
4. Examples are kept in a separate `examples/` directory for clarity

## Configuration Notes

- Site uses Jekyll theme (recommend minimal, minimal-mistakes, or slate for clarity)
- No external dependencies beyond Jekyll
- Course modules can be worked on independently
