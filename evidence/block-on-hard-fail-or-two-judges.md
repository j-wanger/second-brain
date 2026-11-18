---
name: Block only on a deterministic hard fail or two strong judges agreeing
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Block a change only on a deterministic hard fail or when the two strongest judges both call it a regression; a middle-tier regression always escalates, and disagreement, a failed judge call or a timeout becomes a warning, never a pass.

## Sources
- sources/repos/lloydjf__ratchet.md: ratchet/judge/cascade.py and docs/adr/0007-agreement-rules.md (unmeasured here; see skill-edit-judge-cascade-blocked-few)

## History
- 2026-11-18 b138: created from the Ratchet repo study; judge-cascade-with-untrusted-capabilities is about trust lists per judge, not this agreement rule
