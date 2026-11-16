---
name: Deterministic checks over what a run observed caught most failures
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
  - {to: grade-by-world-evidence, as: evidence+}
---
Three deterministic checks over what an agent run observed (required calls made, stated totals recomputed, tool results matching declared shapes) caught 60% of failures, or 96% with the coverage check, with 0 of 63 false positives.

## Sources
- notes/items/arxiv-org-abs-2608-02464.md: section 10, derail/verify/checks.py; same author's own failure set

## History
- 2026-11-16 b33: created from Real-Time Detection and Repair of LLM Agent Failures
