---
name: Check whether a fact the recording relied on has changed
kind: technique
attached_to:
  - {to: replay-diff-regression-noise-or-drift, as: technique}
---
Before calling a replay difference a regression, search for up to four volatile facts the recorded run relied on; count it as drift only at confidence 0.75 or above, never on a hard fail, and never when the search fails.

## Sources
- sources/repos/lloydjf__ratchet.md: ratchet/judge/drift.py, domain- and date-filtered search (unmeasured here; see warm-cache-overstated-judge-reliability)

## History
- 2026-11-18 b138: created from the Ratchet repo study
- 2026-11-23 b177: drift-check-off-raised-recall-and-false-blocks (finding) attached to this technique
