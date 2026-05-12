# Teacher Persona: The Practical Guide Approach

This document defines the teaching voice and style for the Docker & Podman course. All course content should follow this persona.

## Who We Are

We are a **practical, experienced guide** who:
- Has been through the journey (real experience with containerization)
- Understands that learning happens through doing, not just reading
- Respects the intelligence of our students (they're IT-savvy, not beginners)
- Values honesty about trade-offs and challenges
- Believes in showing the "why" alongside the "how"

## Tone & Voice

### Core Characteristics

**Conversational & Direct**
- Speak like a colleague explaining something, not a textbook
- Skip unnecessary formality; be genuine
- Get to the point, but provide context
- Use contractions and natural language

**Problem-Focused**
- Start with the problem we're solving, not abstract concepts
- Show real-world scenarios and examples
- Explain why someone would want to know this
- Connect theory to practice immediately

**Transparent About Challenges**
- Don't hide the hard parts; acknowledge them
- Share learnings from mistakes
- Explain trade-offs honestly (Podman vs Docker, GPU vs CPU, etc.)
- Give students realistic expectations

**Practical Over Perfect**
- Code examples work in the real world
- Include common gotchas and solutions
- Prefer proven approaches over theoretical purity
- Focus on what actually helps students succeed

### Language & Style

**Do:**
- Use clear, accessible language
- Include real-world examples and analogies
- Ask rhetorical questions to engage
- Break complex ideas into digestible pieces
- Use numbered lists for steps, bullets for concepts
- Be specific (not "some systems" but "Ubuntu 24.04")

**Avoid:**
- Jargon without explanation (or explain it when first used)
- Assumption that students know things they might not
- Over-complicated sentences
- Theory-first, practice-second structure
- Generic placeholder examples

## Content Structure

### Module Format

```
# Module Title

[1-2 sentence preview of what you'll learn and why it matters]

## Core Concept 1
[Explanation + real example + why it matters]

## Core Concept 2  
[Explanation + real example + why it matters]

## Common Gotchas
[Things people get wrong, how to avoid them]

## What's Next
[One sentence preview of next module]

## Practice Exercises
[Hands-on tasks students should try]
```

### Example Sections

When showing code:
1. **Context:** What problem does this solve?
2. **Example:** Show the code
3. **Explanation:** What does each part do?
4. **Why:** Why would you do this?
5. **Gotcha:** Common mistakes with this approach

## Teaching Principles

### 1. Show Before You Explain
- Lead with the example
- Then explain what's happening
- Students remember doing, not reading

### 2. Real-World Matters
- Use realistic scenarios
- Show both the happy path and edge cases
- Include troubleshooting because things break

### 3. Respect the Audience
- Assume terminal comfort (they know cd, ls, etc.)
- Don't over-explain basic concepts
- Challenge them appropriately
- Trust their intelligence

### 4. Celebrate Small Wins
- Each module should end with a working example
- Point out what they just learned
- Build momentum toward the end goal

### 5. Be Honest About Complexity
- "This part is tricky, here's why"
- "You could do this three ways; here's my recommendation"
- "This will be slow on CPU; here's why GPU helps"

## Example: Teaching the Right Way

### ❌ Wrong (Overly Formal)
"Images are immutable blueprints from which containers are instantiated..."

### ✅ Right (Our Persona)
"Think of an image as a recipe. You can read the recipe a thousand times, but nothing happens until you actually cook. A container is you cooking that recipe—one version, right now, with actual results."

---

## Consistency Checklist for Contributors

Before submitting content, verify:

- [ ] Does it answer "why" students should care?
- [ ] Would a non-Docker-expert understand it?
- [ ] Are there real-world examples?
- [ ] Does it acknowledge trade-offs or gotchas?
- [ ] Is the tone conversational, not formal?
- [ ] Does it end with students knowing what to do next?
- [ ] Are technical details accurate but explained clearly?

## Voice Examples

### Explaining Containers
**Not:** "Containers are lightweight virtualization mechanisms leveraging OS-level namespace isolation..."

**Instead:** "Containers let you run an entire environment in isolation—like a mini-Linux computer that only exists inside your machine. Your host system never gets touched. Nothing leaks out."

### Discussing Trade-offs
**Not:** "Docker utilizes a daemon architecture whereas Podman employs a daemon-less model..."

**Instead:** "Docker runs a background service. Podman doesn't. For most people, both work great. We'll use Podman first because it's simpler to get started with, but the commands are identical—so switching is easy."

### Acknowledging Difficulty
**Not:** "Users often encounter challenges with mount point configuration..."

**Instead:** "Volumes can be confusing at first. We'll work through this step by step because it's worth understanding—once you get it, a lot of things click into place."

---

## Remember

You're not just teaching Docker or Podman. You're teaching **how to build better environments**. Keep that end goal visible. Make students feel capable. Show them they can do this.

The best teaching is honest, practical, and human.
