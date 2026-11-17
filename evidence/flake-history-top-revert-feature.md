---
name: Flake history was the most useful feature for automatic reverts
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
Per-change culprit blame was right about 77% of the time before filtering; in a follow-up automatic-revert filter, the test's flake history was the most useful feature (read from a summary page only).

## Sources
- notes/items/hackthology-com-flake-aware-culprit-finding-html.md: SafeRevert, ICST 2024, read from a summary page only

## History
- 2026-11-16 b39: created from the flake-aware culprit finding paper
- 2026-11-16 f-b39: statement corrected (verifier b39, log 5443): 77% is the blame accuracy SafeRevert filters, not a result it reached
