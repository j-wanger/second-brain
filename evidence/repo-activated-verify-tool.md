---
name: Verifiers that activate on repo contents behind one tool
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Each verifier (format, build, test) activates on what the repository contains, and all sit behind one verify tool, so the agent calls verify without knowing the build system and build invocation lives in the tool, not in instruction files.

## Sources
- notes/items/engineering-atspotify-com-2025-12-feedback-loops-background-coding-agents-part-3.md: a Maven verifier fires when a pom.xml sits at the root

## History
- 2026-11-16 b11: created from Spotify's feedback-loops post
