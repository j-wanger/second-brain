---
name: "A general dangerous-command classifier failed on unfamiliar tools"
kind: finding
attached_to:
  - {to: holdout-matches-the-claim, as: evidence+}
---
A general classifier of dangerous shell commands scored 0% false positives but recall on unfamiliar tools of 12%, 60% and 40% across three blind holdout tests, so its authors dropped the safety claim.

## Sources
- sources/repos/dripston__seatbelt.md: the plugin README; test sizes and details sit on another branch, not read

## History
- 2026-11-17 b122: created from the seatbelt repo note
