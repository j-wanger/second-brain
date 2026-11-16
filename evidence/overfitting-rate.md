---
name: Overfitting rate of patches that pass a generated test
kind: technique
attached_to:
  - {to: refine-to-green-overfits, as: technique}
---
Overfitting rate = patches that pass the generated test but fail gold or regression tests, divided by patches that pass the generated test.

## Sources
- notes/items/arxiv-org-abs-2511-16858.md: Section 4 of the SWE-bench test-overfitting study
- notes/items/arxiv-org-abs-2506-08311.md: program-repair agent trajectories; the paper's headline 4-5% and 17-26% use all patched tasks, and the note recomputes this rate as 18-53%

## History
- 2026-11-16 b13: created from the SWE-bench test-overfitting study
- 2026-11-16 f-b16: Sources line from the program-repair agent trajectory study, merged from false-pass-rate-among-passes (verifier b16: the same denominator); statement unchanged
