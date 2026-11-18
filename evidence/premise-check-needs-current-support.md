---
name: Check a question's hidden premise against current memory before answering
kind: technique
attached_to:
  - {to: abstain-when-unsupported, as: technique}
---
Extract the old state a question assumes and rule it supported, outdated or unresolved against memory. Never rule it supported without a current item backing it, and do not call it outdated only because no current item supports it.

## Sources
- sources/repos/icedreamc__STALE.md: CUP-Mem premise verifier; overridden items may explain the history but cannot back current advice

## History
- 2026-11-17 b132: created from the STALE repository
