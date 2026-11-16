---
name: A harness that ran the profiler beat a prompt telling the agent to
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
---
On a performance-optimization benchmark, a prompt telling the agent to use the profiler scored 17.6 GSO Opt@1; the harness running the profiler and injecting its summary scored 44.1.

## Sources
- notes/items/arxiv-org-abs-2607-19653.md: PerfAgent Table VII

## History
- 2026-11-16 b33: created from PerfAgent
