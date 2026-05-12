# agent.md - Agent Coordination Guide

This document describes how agents should collaborate on this Docker/Podman course project.

## Project Overview

**Goal:** Build a practical, concise course on containerizing AI agent harnesses (Claude Code, Open Code) with Docker or Podman.

**Delivery:** Static HTML site (MkDocs) with 6 core modules + optional deep-dives.

**Target:** IT-savvy developers with zero Docker/Podman experience.

## Content Guidelines

### Style & Tone

- **Concise** - Each section targets 5-10 minute reads
- **Practical** - Code examples first, explanation after
- **OS-Aware** - All commands shown for Windows → Linux → Mac
- **GPU-Ready** - Examples show both `--gpus all` and CPU-only variants
- **Non-Privileged** - Avoid `sudo`/admin elevation where possible

### Content Structure

Each module should have:

```
# Module Title

[1-2 sentence intro explaining what you'll learn]

## Key Concept 1
[Explanation + code example]

## Key Concept 2
[Explanation + code example]

## What's Next
[Preview of next module]

## Practice Exercises
[Hands-on tasks students should try]
```

### OS Callouts

Use MkDocs tabs for OS-specific commands:

```markdown
=== "Windows (PowerShell)"

    ```powershell
    docker run -it ubuntu:22.04 bash
    ```

=== "Linux & macOS (Bash)"

    ```bash
    docker run -it ubuntu:22.04 bash
    ```
```

**Order:** Always Windows → Linux → Mac (combine Linux/macOS where possible without unnecessary hoops)

### GPU Support

When GPU is relevant, show both variants:

```markdown
=== "With GPU"

    ```yaml
    services:
      ollama:
        runtime: nvidia
        environment:
          - NVIDIA_VISIBLE_DEVICES=all
    ```

=== "Without GPU (CPU)"

    ```yaml
    services:
      ollama:
        image: ollama/ollama:latest
    ```
```

Include note: *Performance is 5-10x slower on CPU. GPU is optional but recommended for frequent use.*

## Agent Responsibilities

### Content Agents

- Write course modules in Markdown with OS callouts
- Focus on clarity for IT-savvy beginners (no unnecessary jargon)
- Pair each concept with runnable examples
- Ensure commands work on Windows 11, Ubuntu/Debian, macOS
- Link to examples in `/examples/` directory

### Example Agents

- Create working, tested code examples
- Each example gets a `README.md` with step-by-step instructions
- Examples should be self-contained (can be run independently)
- Include GPU variants where applicable
- Test on actual Docker/Podman (not hypothetical)

### Technical Review Agents

- Verify all commands run without errors on each OS
- Test examples end-to-end
- Check MkDocs builds without warnings
- Validate cross-references and links
- Ensure GPU examples work with/without NVIDIA

### QC Agents

- Use `human_qc.md` checklist before sign-off
- Verify readability for target audience
- Confirm OS coverage (Windows, Linux, Mac)
- Check technical accuracy
- Ensure examples are complete and runnable

## File Organization

```
docs/courses/
├── 01-getting-started.md          # Module 1 (COMPLETE)
├── 02-fundamentals.md             # Module 2 (COMPLETE)
├── 03-custom-images.md            # Module 3 (COMPLETE)
├── 04-networking.md               # Module 4 (COMPLETE)
├── 05-agent-setup.md              # Module 5 (COMPLETE)
├── 06-llm-integration.md          # Module 6 (COMPLETE)
├── 07-building-with-agents.md     # Module 7 (CAPSTONE - COMPLETE)
├── 08-troubleshooting-cleanup.md  # Module 8 (PRACTICAL - COMPLETE)
└── deep-dives/
    ├── databases.md               # Optional (COMPLETE)
    ├── vcs-setup.md               # Optional (COMPLETE)
    └── gui-in-container.md        # Optional (COMPLETE)

docs/resources/
├── examples.md                # Links to examples
├── faq.md                     # Common questions
└── troubleshooting.md         # Problem solutions

examples/
├── basic-container/           # Dockerfile + Python app
├── claude-code-agent/         # Claude Code in container
├── open-code-agent/           # Open Code in container
├── ollama-setup/              # Ollama docker-compose
└── database-example/          # PostgreSQL + agent
```

## Definition of Done

A module or example is complete when:

- [ ] Content written and concise (5-10 min reads)
- [ ] OS callouts for Windows → Linux → Mac
- [ ] GPU support shown (with/without NVIDIA)
- [ ] All commands tested on actual Docker/Podman
- [ ] Examples linked and verified
- [ ] MkDocs builds without warnings
- [ ] Cross-references validated
- [ ] human_qc.md checklist passed
- [ ] PR reviewed and approved
- [ ] Merged to `main`

## Branching Strategy

- `main` - Published course (stable)
- `trunk` - Development branch (default)
- Feature branches:
  - `module/02-fundamentals` - Content work
  - `example/claude-code-agent` - Example code
  - `fix/typo-in-module-1` - Bug fixes

## Key Coordination Points

1. **Content-to-Example Linking:** When a module references example code, verify the example exists and link is correct

2. **Module Cross-References:** Modules reference each other (e.g., "see Module 3" for deeper dive). Verify links work.

3. **OS Coverage:** Every command-heavy section needs Windows/Linux/Mac variants

4. **GPU Variants:** Any GPU-relevant example must show both `--gpus all` and CPU-only versions

5. **MkDocs Validation:** Before marking complete, run:
   ```bash
   mkdocs build  # Should have zero warnings
   ```

## Communication

- Use commit messages to explain WHY (not WHAT)
- Keep PRs focused (one module or one example per PR)
- Reference course goals: practical, concise, OS-aware, GPU-ready
- When unsure, check CLAUDE.md for project vision

## Course Completion Timeline (Suggested)
## Course Completion Timeline (Suggested)

- Modules 1-2: Foundation (complete)
- Modules 3-4: Building & networking (complete)
- Modules 5-6: Agent setup + LLM integration (complete)
- Modules 7-8: Capstone & troubleshooting (complete)
- Deep-dives: All three complete (databases, VCS, GUI)
- Examples: Priority order → claude-code-agent, open-code-agent, ollama-setup


## Quality Standards

- **Accuracy:** All code is tested, not hypothetical
- **Clarity:** Assumes zero Docker experience but terminal comfort
- **Completeness:** Every concept has a working example
- **Consistency:** Style, terminology, structure across all modules

---

**Remember:** The end goal is a student who can containerize an AI agent harness and connect it to cloud or local LLMs. Stay focused on that outcome.
