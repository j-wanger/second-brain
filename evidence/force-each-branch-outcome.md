---
name: Force each branch outcome and credit it only on reach, activation, detection, attribution
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Force each branch outcome with one mutant, run only tests that reached that decision, and credit it as checked only if it was reached, the trace changed, a test failed, and the first trace difference names it.

## Sources
- notes/items/arxiv-org-abs-2610-33708.md: Sec. 2.3-2.4; timeouts and OOM get no credit; crashes count as detection, so it measures detection, not assertion strength

## History
- 2026-11-16 b27: created from Veritas
