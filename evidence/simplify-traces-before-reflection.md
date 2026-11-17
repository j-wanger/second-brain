---
name: Strip bulk tool output from traces before a reflector reads them
kind: technique
attached_to:
  - {to: verbal-reflection-on-failure, as: technique}
---
Before an update agent reflects on a failed run, strip find and grep output, raw file contents and info-level logs from the trace; keep commands, file paths, key error lines and the agent's reasoning.

## Sources
- notes/items/arxiv-org-abs-2608-06153.md: GSE section 3.1 trace simplification; not ablated on its own

## History
- 2026-11-16 b56: created from GSE
