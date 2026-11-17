---
name: A proof of concept measured its own fixture, not the target
kind: finding
attached_to:
  - {to: run-the-change-to-verify, as: evidence-}
---
An executed proof of concept measured its own nonce rather than the library's leak, so a run test can confirm a claim on the strength of its own fixture.

## Sources
- notes/items/arxiv-org-abs-2604-19049.md: Refute-or-Promote Section 5, "PoC self-contamination"; single case

## History
- 2026-11-16 b51: created from Refute-or-Promote
