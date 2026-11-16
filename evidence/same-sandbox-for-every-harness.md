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

## History
- 2026-11-16 b18: created from Harness or Model?
- 2026-11-16 b21: Sources line from Hermit; statement unchanged
