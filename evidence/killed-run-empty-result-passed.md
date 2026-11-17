---
name: A killed eval run's empty result read as a pass
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A killed eval run left an empty result that read as a pass; the fix made a run fail when any case exits non-zero, and added a stop guard.

## Sources
- notes/items/gh-fullsend-ai-agent-eval-harness.md: release 1.63.0 (#300)

## History
- 2026-11-16 b45: created from the agent-eval-harness study
