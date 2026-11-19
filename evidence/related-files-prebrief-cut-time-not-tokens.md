---
name: A related-files pre-brief for a reviewer cut time but not tokens
kind: finding
attached_to:
  - {to: precompute-before-the-question, as: mixed}
---
A model-scored related-files pre-brief for a code reviewer moved fresh input tokens by -4% to +1.4% but cut wall time 8% to 19% in all three comparisons; it was retired because its candidates excluded the changed files where findings live.

## Sources
- sources/repos/kunchenguid__no-mistakes.md: benchmarks/issue-1055; n=3, n=1 and n=3 launches on two changes, model switched mid-run, quality by findings-count parity

## History
- 2026-11-18 b136: created from the no-mistakes repo study
- 2026-11-18 x: attached both for and against precompute-before-the-question; now one mixed attachment (owner ruling: mixed type)
