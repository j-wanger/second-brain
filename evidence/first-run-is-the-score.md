---
name: Take the first scheduled run as the score, on whole difficulty bands
kind: technique
attached_to:
  - {to: preregister-runs-keep-failures, as: technique}
---
Fix in advance that the first scheduled run is the score, before reading any results, and draw the evaluation set as whole difficulty bands rather than chosen tasks, so neither the run nor the task selection is tuned.

## Sources
- notes/items/arxiv-org-abs-2610-04433.md: sec. 4.2; the 45-task set is the whole of the two hardest SWE-bench Verified bands, the rest form a separate pool

## History
- 2026-11-16 f-b18: created (verifier b18: a preregistration technique that had been folded into a finding's Sources line)
