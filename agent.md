# agent.md - Agent Coordination Guide

This document describes how agents should collaborate on this project.

## Agent Responsibilities

### Content Agents
- Write and refine course modules (Markdown files in `docs/courses/`)
- Ensure content is clear, example-driven, and pedagogically sound
- Create diagrams/visuals as needed (SVG or links to tools)
- Maintain consistency across modules in tone and structure

### Technical Agents
- Build and test examples in the `examples/` directory
- Verify Docker/Podman commands work as documented
- Create Dockerfiles and docker-compose files for course examples
- Validate GitHub Pages Jekyll configuration

### Review Agents
- Review course content for technical accuracy
- Test example code against the course documentation
- Check for broken links and missing cross-references
- Validate Jekyll build succeeds

## Key Coordination Points

1. **Content-to-Example Linking:** When a course module references example code, ensure the example exists in `examples/` and link is correct
2. **Jekyll Build Validation:** Before merging, verify `docs/` builds successfully with Jekyll
3. **Cross-Module References:** Use consistent anchor links and module numbering
4. **Example Testing:** All Docker/Podman examples should be tested in an actual container environment

## Branching Strategy

- `main` - published course (GitHub Pages builds from this)
- `trunk` - development branch for new content
- Feature branches: `content/module-name`, `examples/feature-name`, `fix/issue-name`

## Definition of Done

A module or example is complete when:
- [ ] All code/content is written and reviewed
- [ ] Examples are tested to run successfully
- [ ] Jekyll build passes without warnings
- [ ] Cross-references and links are validated
- [ ] Module is integrated into course index
- [ ] PR is approved and merged to main
