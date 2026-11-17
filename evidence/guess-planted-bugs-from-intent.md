---
name: Ask a model to guess the planted bugs from the intent alone
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
From the intent and interface only, ask a model to list the most likely bugs and compare with the planted ones; high overlap means the planted bugs match common bug shapes and are easy for reasons unrelated to context.

## Sources
- notes/items/arxiv-org-abs-2506-12286.md: the note's proposal, adapted from the paper's probes; unmeasured

## History
- 2026-11-16 b67: created from The SWE-Bench Illusion
