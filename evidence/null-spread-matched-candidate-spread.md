---
name: Null-control replicates spread as widely as seven different edits
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
On one run of 7 candidates over 30 validation tasks, the 7-way null-control replicate spread (0.567-0.603) could not be told from the across-candidate spread (0.570-0.607); paired SE ran 0.022-0.035 against per-edit effects of 0.011-0.05.

## Sources
- sources/repos/skillberry-ai__cap-evolve.md: core/cap_evolve/footprint.py docstring on run_finalrun6; one run

## History
- 2026-11-18 f-b156: created (verifier b156, missed item): cap-evolve item 35 states this measured result, which b156 folded into the footprint item and did not store
