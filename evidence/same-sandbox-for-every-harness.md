---
name: Give every compared harness the same sandbox
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
Run each trial in its own fresh microVM and clone with each harness's own sandbox disabled, so every harness compared faces the same limits.

## Sources
- notes/items/arxiv-org-abs-2609-11987.md: one KVM microVM per run, 1,200 s wall clock; the image digest was left unpinned
- notes/items/gh-infini-ai-lab-hermit.md: eight context-evolution methods run on the same data, judge and sandbox under one loop interface (unmeasured)

- notes/items/docker-com-blog-why-microvms-the-architecture-behind-docker-sandboxes.md: a reused sandbox carries packages and history into the next candidate, so each graded run gets a fresh create and remove (the note's reasoning, unmeasured)

## History
- 2026-11-16 b18: created from Harness or Model?
- 2026-11-16 b21: Sources line from Hermit; statement unchanged
- 2026-11-16 b54: gained a Sources line from Docker's microVM sandboxes post
