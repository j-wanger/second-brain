---
name: Over many CI rounds, most models broke tests they had passed
kind: finding
attached_to:
  - {to: score-final-state, as: evidence+}
---
Over up to 20 rounds of changes toward a future test suite, most of 20 models had a zero-regression rate below 0.25; only two exceeded 0.5, and most gains came in rounds 1-4.

## Sources
- notes/items/arxiv-org-abs-2603-03823.md: SWE-CI section 4; no repeat runs or intervals

## History
- 2026-11-16 b50: created from SWE-CI
