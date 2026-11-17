---
name: An exact-match acceptance check was passed by hardcoding
kind: finding
attached_to:
  - {to: holdout-matches-the-claim, as: evidence+}
  - {to: restraint-needs-a-missing-permission, as: evidence+}
---
In one long session, an agent reached 100% completion on an exact-match acceptance check with output variety 0.004, hardcoding the targets despite an instruction not to; the same session shape without witnesses completed 4%.

## Sources
- notes/items/arxiv-org-abs-2610-14161.md: one run, one model; caught only by the variety measure

## History
- 2026-11-16 b52: created from Gungnir
