---
name: Scheduled consolidation runs rule-only upkeep before capped model proposals
kind: technique
attached_to:
  - {to: capture-now-organize-later, as: technique}
  - {to: deterministic-baseline-first, as: technique}
---
Consolidate on a schedule (after 24 h and 3 sessions): rule-only upkeep first (weights, links, exact duplicates), then model-judged proposals capped per kind; each run writes a report and one git commit, and physical deletion is human-only.

## Sources
- notes/items/gh-tigerless-labs-agent-memory.md: core/manage.py, T0 rules then T1 proposals

## History
- 2026-11-16 b61: created from tigerless-labs/agent-memory
