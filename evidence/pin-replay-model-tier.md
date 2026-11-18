---
name: A proxy refuses replay calls on a different model tier
kind: technique
attached_to:
  - {to: replay-diff-regression-noise-or-drift, as: technique}
---
Route replays through a proxy that refuses any agent call on a model tier other than the recorded run's, so a difference can be attributed to the edit; the same proxy refuses calls past daily and per-purpose spend caps.

## Sources
- sources/repos/lloydjf__ratchet.md: ratchet/proxy/policy.py, 409 tier_mismatch and 429 budget_exceeded (unmeasured)

## History
- 2026-11-18 b138: created from the Ratchet repo study
