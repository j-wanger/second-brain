---
name: Hold per-stage spend caps in a ledger that refuses silent changes
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Store a dollar cap per experiment stage in a shared ledger; a run whose cap differs from the stored one aborts unless explicitly amended, and a run refuses to start without a recorded user spending authorization.

## Sources
- sources/repos/Weypher__agent-failure-memory.md: harness/stage_budget.py and the m3 protocol (unmeasured)

## History
- 2026-11-17 b108: created from the failure-memory study's repo
