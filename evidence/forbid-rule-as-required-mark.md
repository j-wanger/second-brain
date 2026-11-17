---
name: Rewrite a ban as a visible required mark a regex can check
kind: technique
attached_to:
  - {to: match-instruction-form-to-failure, as: technique}
  - {to: deterministic-baseline-first, as: technique}
---
Where a forbid rule can be rewritten as a visible required mark in the output, check that mark with a regex instead of relying on the model to hold the ban.

## Sources
- notes/items/arxiv-org-abs-2604-20911.md: the note's inference; the paper's reframe test was never run, so whether rewording alone helps is untested
- sources/repos/YeranG30__alignment-decay.md: the repo defines easy and hard rules of each type and an ablation restating a ban as the same behaviour put positively (no bullets as always numbered lists); no result in the repo

## History
- 2026-11-17 b84: created from the omission-versus-commission rule decay paper
- 2026-11-17 b108: Sources line from the TASEF repo
