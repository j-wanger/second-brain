---
name: Lint each task's image for leaked tests or solution
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
Before a task is admitted, deterministic checks require a canary string, a Dockerfile that never references tests or solution, and no privileged containers; the harness flags any COPY or ADD of tests or solution into the agent image.

## Sources
- notes/items/arxiv-org-abs-2601-11868.md: Terminal-Bench 2.0 CI checks (B.2); the COPY rule is in Harbor's lint code, not the paper
- notes/items/gh-bugyal-skeptic.md: static lint flags solution/ or tests/ inside the Docker build context with no .dockerignore, and instruction text linking to the fixing PR

## History
- 2026-11-16 b17: created from Terminal-Bench 2.0
- 2026-11-16 b21: Sources line from skeptic; statement unchanged
