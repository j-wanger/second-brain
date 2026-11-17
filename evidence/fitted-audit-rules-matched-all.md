---
name: Audit rules broadened to match hand verdicts matched them all
kind: finding
attached_to:
  - {to: holdout-matches-the-claim, as: evidence+}
---
An audit tool's regex rules were broadened, with layouts hard-coded per run, until all 48 cells matched the hand verdicts; its 48 of 48 agreement is a fit to those labels, not independent validation.

## Sources
- notes/items/arxiv-org-abs-2606-28430.md: Building to the Test _audit-tool README; the no-op ablation is the stronger evidence

## History
- 2026-11-16 b51: created from Building to the Test
