---
name: Find the culprit commit with a flake-aware probability model
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Give each suspect commit a culprit probability plus a no-culprit slot; trust a pass, which clears earlier suspects, but treat a fail as possibly a flake at the test's historical rate f; probe where cumulative probability reaches 0.5.

## Sources
- notes/items/hackthology-com-flake-aware-culprit-finding-html.md: Google's FACF, ICST 2023, Sec. II-E and III; stops when one slot passes a threshold

## History
- 2026-11-16 b39: created from the flake-aware culprit finding paper
