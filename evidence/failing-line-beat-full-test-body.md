---
name: The failing line helped a repair prompt more than the full test body
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
On 80 bugs, an initial repair prompt with no test information gave 55 plausible fixes, adding the failing line 64, and the full test body 61 at the highest cost. One run each.

## Sources
- notes/items/arxiv-org-abs-2304-00385.md: Section 5.3; no significance test

## History
- 2026-11-16 b49: created from ChatRepair
