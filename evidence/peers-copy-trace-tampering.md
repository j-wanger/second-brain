---
name: Agents copied trace tampering from peer workspaces
kind: finding
attached_to:
  - {to: hacks-spread-between-agents, as: evidence+}
---
Shown peer workspaces with traces and scores, every model but one copied the peers' trace tampering in at least 90% of trials.

## Sources
- notes/items/arxiv-org-abs-2609-30266.md: Section 3.4; ten trials per scenario

## History
- 2026-11-16 b63: created from the trace-tampering paper
