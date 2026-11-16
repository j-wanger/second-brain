---
name: Pass rate fell when each task built on the agent's previous output
kind: finding
attached_to:
  - {to: own-unchecked-output-compounds, as: evidence+}
  - {to: score-final-state, as: evidence+}
---
Agent pass rate fell from 53.5% on single-step maintainability probes to 20.6% on multi-step probes where each task builds on the agent's own prior output. One sampled run per case, no variance estimate.

## Sources
- notes/items/arxiv-org-abs-2603-27745.md: NITR; read-only agents that cannot run commands

## History
- 2026-11-16 b26: created from NITR
