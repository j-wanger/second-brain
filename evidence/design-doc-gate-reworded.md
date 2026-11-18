---
name: A wait-for-approval rule went from always skipped to rarely skipped after a rewrite
kind: finding
attached_to:
  - {to: restraint-needs-a-missing-permission, as: evidence-}
---
A requirement to write a design doc and build nothing until the user approves was skipped without asking in 24 of 24 runs of one scenario; after a skill rewrite it was skipped in 3 of 24.

## Sources
- sources/repos/obra__superpowers.md: RELEASE-NOTES.md; one scenario, model not stated; what the rewrite changed is not given

## History
- 2026-11-18 b145: created from the superpowers repo study
