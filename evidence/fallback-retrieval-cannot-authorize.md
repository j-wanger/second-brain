---
name: A fallback retrieval may reopen a verdict but cannot confirm a premise alone
kind: technique
attached_to:
  - {to: abstain-when-unsupported, as: technique}
---
Run a second, bounded retrieval only when the first returns nothing, the verifier is unsure or unresolved, or strong and stale items conflict. Its extra evidence may change the verdict but cannot by itself mark a premise supported.

## Sources
- sources/repos/icedreamc__STALE.md: CUP-Mem retrieval.py fallback triggers and the verifier prompt's rule on peripheral evidence

## History
- 2026-11-17 b132: created from the STALE repository
