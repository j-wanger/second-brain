---
name: An in-loop oracle multiplied run time and ended self-written tests
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
With a hidden test oracle in the loop, one agent wrote no spec files of its own and took 65 to 221 minutes, against 17 to 27 minutes without it.

## Sources
- notes/items/arxiv-org-abs-2606-28430.md: Building to the Test; one task, three repeats; without the oracle it wrote 10 to 11 spec files per run

## History
- 2026-11-16 b51: created from Building to the Test
