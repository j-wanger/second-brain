---
name: Probe the exact served model before each phase
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
A preflight check probes the exact model backend the run will use before each phase; the model's own report of its identity or cutoff counts as advisory only.

## Sources
- notes/items/arxiv-org-abs-2609-11987.md: changed to probe the exact backend after an incident

## History
- 2026-11-16 b18: created from Harness or Model?
