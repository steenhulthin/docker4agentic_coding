---
layout: home
title: Docker & Podman for Isolated Development
---

# Docker & Podman for Isolated Development

Welcome to a comprehensive course on using Docker and Podman to create clean, isolated development environments that don't affect your host system.

## Why This Course?

Modern development often involves juggling multiple tools, languages, and versions. Installing everything directly on your machine can lead to:
- **Dependency conflicts** between projects
- **System clutter** that's hard to clean up
- **Version mismatches** across team members
- **Production/development parity issues**

Containerization solves all of these problems by isolating your entire development environment.

## What You'll Learn

This course teaches you:
- **Docker fundamentals** - images, containers, and containerization
- **Building applications** - Dockerfiles, multi-stage builds, best practices
- **Container networks** - communication between containers
- **Volumes and persistence** - managing data in containers
- **Podman** - Docker-compatible containerization without a daemon
- **Real-world workflows** - local development, CI/CD, and deployment patterns

## Course Modules

{% for course in site.courses %}
- [**{{ course.title }}**]({{ course.url }}) - {{ course.description }}
{% endfor %}

## Who Is This For?

- **Developers** who want to keep their system clean
- **DevOps engineers** who need to understand containerization
- **Teams** coordinating across different machines
- **Anyone** interested in reproducible environments

## Getting Started

Start with **Module 1: Getting Started** and work through the modules in order. Each module includes hands-on examples you can run locally.

All examples require Docker or Podman installed. See Module 1 for installation instructions.

---

**Last Updated:** May 2026  
**Repository:** [docker4agentic_coding](https://github.com/steenhulthin/docker4agentic_coding)
