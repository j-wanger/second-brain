---
name: A judge cascade detected skill-edit regressions but blocked few
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
On 35 synthetic labeled skill edits, a three-tier model judge cascade detected 20 of 25 regressions but blocked only 9 of 25, holding 7 of 8 cosmetic edits for review; single-tier judges falsely blocked 6 to 8 of 8.

## Sources
- notes/items/gh-lloydjf-ratchet.md: README numbers, not re-run; tasks and regressions are model-generated and not labelled by humans

## History
- 2026-11-17 b68: created from Ratchet
