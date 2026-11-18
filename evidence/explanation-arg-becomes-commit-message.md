---
name: Each tool call's stated reason becomes its commit message
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Every tool takes a required one-sentence explanation of why it is being called, and that text becomes the commit message for the change, so each action carries its stated reason in history.

## Sources
- sources/repos/dagger__container-use.md: mcpserver/args.go and repository/git.go (unmeasured)

## History
- 2026-11-17 b121: created from the container-use repo study
