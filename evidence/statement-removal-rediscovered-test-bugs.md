---
name: Removing test statements one at a time rediscovered real test bugs
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---

On 200 Go standard library test files (400 runs), flagging tests that still passed with one statement removed rediscovered three past bugs. Cost grew linearly, up to 2.8 hours a file; precision is unknown, with known false-positive classes.

## Sources
- notes/items/gh-trailofbits-necessist.md: Necessist paper section IV; 4,280 candidates in a 6,250-line file

## History
- 2026-11-16 b29: created from Necessist
