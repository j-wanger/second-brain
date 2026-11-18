---
name: Edit formats tied on one-line fixes but differed in failed edits and re-reads
kind: finding
attached_to:
  - {to: tool-interface-is-context, as: evidence+}
---
On 40 one-line bug-fix tasks (600 runs, three models) every edit format nearly saturated; hashline cut re-reads (1.05 vs 1.40 a run for one model) and patch had the most failed edits, 16 in 200 runs against 3 for hashline.

## Sources
- sources/repos/skeeto__prospero.md: tests/bench/RESULTS.md; synthetic one-line mutations with the buggy line quoted; 40 to 80 runs a cell; a later run of another model passed all 120 in every format

## History
- 2026-11-18 b156: created from the Prospero repo study
