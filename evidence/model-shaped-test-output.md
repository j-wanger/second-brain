---
name: Shape test output for a model reader
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
Print a few lines and log the rest to a file, put ERROR and its reason on one line so grep finds it, and precompute summary counts, so the agent reads the failure without flooding its context.

## Sources
- notes/items/anthropic-com-engineering-building-c-compiler.md: "Put yourself in Claude's shoes" section

## History
- 2026-11-16 b32: created from the C compiler post
