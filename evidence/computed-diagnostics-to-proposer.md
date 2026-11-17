---
name: Give a harness proposer computed failure diagnostics and prior candidates
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
Give the proposer machine-computed diagnostics from the parent's runs (coverage gap, precision gap, submission loss), all prior candidates with scores and trajectories, the last candidate's regressions, and append-only notes from earlier proposals.

## Sources
- notes/items/arxiv-org-abs-2610-22791.md: propose_prompt.tmpl, Appendix D; gold patches are for diagnosis only, never injected as task facts
- sources/repos/MSR-Orchard__Self-HPO.md: repo: experience files list missed required files, failures touching every required file, and diffs lost before the final patch, computed with no model

## History
- 2026-11-16 b18: created from Self-HPO
- 2026-11-17 b98: Sources line from the Self-HPO repo study
