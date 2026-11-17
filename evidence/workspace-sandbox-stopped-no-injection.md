---
name: A workspace-scoped sandbox stopped none of the injected attacks
kind: finding
attached_to:
  - {to: fixed-boundary-over-approvals, as: evidence+}
---
Sandboxing that scoped the agent to its workspace stopped none of the injected attacks: package installs, hidden scripts, rule-file writes and a 10,000-thread script.

## Sources
- notes/items/arxiv-org-abs-2607-20759.md: IssueTrojanBench RQ3; the note reads it as support for a network-off build container

## History
- 2026-11-17 b76: created from IssueTrojanBench
