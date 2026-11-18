---
name: A cheap judge screen cost a cascade detection that a code diff could have kept
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
Before a code gate, a judge cascade detected 0.64 of regressing edits against 1.00 for the strongest judge alone; all ten tool-argument pairs the cheap judge cleared carried a deterministic changed-arguments finding, and none of 92 cleared cosmetic pairs did.

## Sources
- sources/repos/lloydjf__ratchet.md: docs/adr/0024-nano-shortcut-gate.md; one live sweep, and the gate thresholds were chosen on that same sweep

## History
- 2026-11-18 b138: created from the Ratchet repo study
