# human_qc.md - Human QC Verification

This document outlines the human verification process for course content and examples. Use this checklist before marking content as complete.

## Content Review Checklist

### Readability & Clarity
- [ ] Content is concise (no section exceeds 5-10 min read time)
- [ ] Language is accessible to IT-savvy beginners
- [ ] Technical jargon is explained on first use
- [ ] All examples have clear explanation of what they do and why
- [ ] No typos or grammatical errors

### OS Coverage
- [ ] Windows (PowerShell) section is present and tested
- [ ] Linux (Bash) section is present and tested
- [ ] Mac section is present or combined with Linux without unnecessary hoops
- [ ] Callout order follows: Windows → Linux → Mac
- [ ] Commands are non-privileged where possible (no unnecessary `sudo`/`admin`)

### Technical Accuracy
- [ ] All commands have been run and verified to work
- [ ] Container syntax is correct for both Docker and Podman
- [ ] GPU examples show both `--gpus all` and CPU-only variants
- [ ] Code examples follow best practices
- [ ] Links to examples are valid and up-to-date

### Completeness
- [ ] Module links to related modules (if applicable)
- [ ] Navigation paths are clear (previous/next module suggested)
- [ ] External references (if any) are working links
- [ ] All callouts are complete (not partially filled)

---

## Example Code Review Checklist

### Functionality
- [ ] Example code runs without errors on clean system
- [ ] Output matches documentation
- [ ] Example demonstrates the intended concept clearly
- [ ] Code is well-commented for learners

### Docker/Podman Compliance
- [ ] Dockerfile follows best practices (layer organization, caching)
- [ ] Image size is reasonable (not bloated)
- [ ] Example works with both Docker and Podman
- [ ] Example includes GPU variant (if applicable to topic)

### Documentation
- [ ] Example has a README.md explaining purpose and usage
- [ ] README includes step-by-step instructions
- [ ] Commands are shown for all three OS families
- [ ] Troubleshooting section included (if common issues exist)

---

## Agent Harness Examples (Claude Code / Open Code)

### Environment Setup
- [ ] Container includes all dependencies for the agent harness
- [ ] Agent can initialize and run basic commands
- [ ] Example project can be accessed/modified from within container
- [ ] Terminal/shell works correctly within container

### Cloud LLM Integration
- [ ] API key injection method is secure (env vars, not hardcoded)
- [ ] Example shows connection to cloud API (or mock it safely)
- [ ] Documentation explains how to configure personal API keys

### Local LLM Integration (Ollama)
- [ ] Ollama runs in separate container successfully
- [ ] Networking between agent container and Ollama container works
- [ ] Agent harness can query local model
- [ ] GPU passthrough works (if NVIDIA available)
- [ ] Graceful fallback or clear error if GPU not available

---

## GPU Support Verification (when applicable)

### Tested Scenarios
- [ ] Example runs with `--gpus all` on GPU-enabled system
- [ ] Example runs without GPU flag on GPU-enabled system (CPU fallback)
- [ ] Example runs on system with no GPU
- [ ] Documentation clearly states GPU vs CPU performance expectations
- [ ] Error messages are helpful if GPU setup is incomplete

---

## MkDocs Build Verification

- [ ] `mkdocs build` completes without errors
- [ ] `mkdocs build` completes without warnings
- [ ] Generated HTML pages load correctly
- [ ] Navigation menu is complete and working
- [ ] Code blocks render correctly (syntax highlighting works)
- [ ] Images load correctly (if any)
- [ ] Links are not broken

---

## Sign-Off

**Reviewer Name:** [Your name]  
**Date Reviewed:** [Date]  
**Module/Example:** [Which module/example]  
**Status:** 
- [ ] Approved - ready to merge
- [ ] Minor Issues - document below, still merge-able
- [ ] Major Issues - do not merge, needs rework

**Notes/Issues Found:**
```
[List any issues found and resolution]
```

---

## When QC Is Required

**Always required for:**
- First draft of any core module (1-6)
- Any new example code
- Significant rewrites or refactors
- New deep-dive module

**May be skipped for:**
- Typo fixes
- Minor clarifications (single sentence changes)
- Link updates
- Theme/styling changes (if content unchanged)

Use judgment: if you're unsure, do a QC pass.
