---
name: A reviewer's verdict comes through a schema, and a failed backend gets its own exit
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
Run the reviewer with read-only tools and without the caller's settings or hooks, force its output through a JSON schema with a two-value verdict enum, and exit distinctly for no backend and for a backend that ran but failed.

## Sources
- notes/items/gh-tillmeier-claude-code-guardrails.md: scripts/review-backend.sh and review-findings.schema.json; an empty result envelope counts as failed; unmeasured

## History
- 2026-11-16 b47: created from the claude-code-guardrails study
