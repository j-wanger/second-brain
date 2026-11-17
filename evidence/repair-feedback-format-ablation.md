---
name: Richer repair feedback fixed slightly more, with dynamic feedback cheapest
kind: finding
attached_to:
  - {to: feedback-names-the-failure, as: evidence+}
---
On 80 single-line bugs: bare 'not correct' gave 58 plausible fixes, name plus error 61, plus failing line 62, dynamic feedback 64 at the lowest cost ($0.061 against $0.071). One run each, no significance test.

## Sources
- notes/items/arxiv-org-abs-2304-00385.md: Section 5.3; differences of 3 to 6 bugs at temperature 1

## History
- 2026-11-16 b49: created from ChatRepair
