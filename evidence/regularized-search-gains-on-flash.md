---
name: The same harness search gained more on a weaker frozen model
kind: finding
attached_to:
  - {to: regularize-search-moves, as: evidence+}
  - {to: self-improvement-gain-tracks-base-model, as: evidence-}
---
With Gemini 3.5 Flash frozen, the coding search went from 64.6 to 78.7 on Terminal-Bench 2.1 and 76.8 to 79.0 on SWE-bench Verified, larger gains than with Claude Opus 4.8 (74.2 to 80.2, 82.0 to 83.8).

## Sources
- sources/repos/google-research__rrsi.md: README; single reported run; the proposer, analyst and critic models for this run are not stated

## History
- 2026-11-17 b129: created from the RRSI repo study
