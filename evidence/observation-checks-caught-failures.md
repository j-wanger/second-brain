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
- sources/repos/sunnydubey1111__agent-trajectory-sentinel.md: repo README; checks frozen and rescored on 120 episodes at disjoint seeds kept 0/64 false positives; written from the serving arm's failures

## History
- 2026-11-16 b33: created from Real-Time Detection and Repair of LLM Agent Failures
- 2026-11-18 b158: Sources line from the agent-trajectory-sentinel repo study; statement unchanged
