---
name: "Apply a context element through an extension written at launch"
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Apply one context element by writing a small extension at launch that appends fixed text to the system prompt before the agent starts, or registers a tool, keeping the element outside the repository the agent sees.

## Sources
- notes/items/gh-tiann-hapi.md: titleExtension.ts passed with --extension; that it is cleaner than editing AGENTS.md is the note's inference

## History
- 2026-11-17 b69: created from HAPI
