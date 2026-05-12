# Docker & Podman for Agentic Coding

A comprehensive GitHub Pages course teaching Docker and Podman for isolated development environments.

## Quick Start

### Build and Serve the Site Locally

```bash
cd docs
bundle install  # Install Jekyll dependencies
bundle exec jekyll serve
```

The site will be available at `http://localhost:4000/docker4agentic_coding`

### Project Structure

```
.
├── docs/                 # GitHub Pages source (Jekyll)
│   ├── _config.yml       # Jekyll configuration
│   ├── index.md          # Home page
│   ├── assets/           # CSS, images, etc.
│   ├── _layouts/         # HTML templates
│   ├── _includes/        # Reusable HTML fragments
│   ├── courses/          # Course modules (Markdown)
│   ├── Gemfile           # Ruby dependencies
│   └── Gemfile.lock      # Locked dependency versions
├── examples/             # Practical code examples
│   ├── basic-app/        # Example application
│   ├── multi-container/  # Docker Compose examples
│   └── development-workflows/
├── CLAUDE.md             # Project documentation for agents
├── agent.md              # Agent coordination guide
└── README.md
```

## Course Modules

1. **Module 1: Getting Started** - Installation and basic concepts
2. **Module 2: Docker Basics** - Images, containers, Dockerfiles (in progress)
3. **Module 3: Containers & Images** - Advanced image building (in progress)
4. **Module 4: Networking & Volumes** - Data persistence and networks (in progress)
5. **Module 5: Podman & Comparison** - Podman specifics (in progress)
6. **Module 6: Real-world Workflows** - Practical patterns (in progress)

## Development Workflow

### Adding Course Content

1. Create a new Markdown file in `docs/courses/`
2. Add YAML frontmatter (see `01-getting-started.md` for example)
3. Write content in Markdown with code examples
4. Build and test locally: `bundle exec jekyll serve`
5. Commit and push to `trunk` branch
6. Create PR to `main` for review

### Adding Examples

1. Create example code in `examples/` directory
2. Test the Docker/Podman commands locally
3. Add README.md in the example directory explaining it
4. Link to examples from course modules
5. Commit and push

## Technologies

- **Jekyll** - Static site generator (GitHub Pages native)
- **Markdown** - Course content format
- **Minima** - Clean Jekyll theme
- **Docker/Podman** - Containerization tools (subject matter)

## Deployment

The site is automatically deployed to GitHub Pages when changes are pushed to the `main` branch.

**Current Site:** https://steenhulthin.github.io/docker4agentic_coding

## Contributing

This project uses agent coordination for collaborative development. See `agent.md` for guidelines on:
- Content agent responsibilities
- Technical validation
- Review processes
- Branch strategy

## License

This course material is provided as-is for educational purposes.

---

**Status:** In development - Module 1 complete, Modules 2-6 in progress  
**Last Updated:** May 2026
