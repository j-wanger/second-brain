---
name: "Run the reviewer on a redacted copy with no settings, tools servers or tokens"
kind: technique
attached_to:
  - {to: keep-private-values-out-of-context, as: technique}
---
Run the reviewer on a redacted snapshot copy with read, grep and glob only, no settings sources (instructions file, hooks, memory), an empty tool-server config and an allowlisted environment; scanner-found secrets are redacted first.

## Sources
- notes/items/gh-openqodex-openqodex.md: reviewer launch flags in one pre-push reviewer; read, not run

## History
- 2026-11-16 b14: created from OpenQodex
