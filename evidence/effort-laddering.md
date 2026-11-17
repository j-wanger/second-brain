---
name: Run at low effort first; retry once at top effort on a failed check
kind: technique
attached_to:
  - {to: match-compute-to-difficulty, as: technique}
---
Run at lowest effort; on a failed external check, retry once at top effort. In replay it matched top effort's success, saving 25.3%, 41.5% and 15.5% on three benchmarks; on a fourth it cost more for four of eight models.

## Sources
- notes/items/arxiv-org-abs-2610-34491.md: Sec. 3.4, Appendix H; a pure replay over recorded single runs, not a live policy; needs a reliable external check
- sources/repos/KaiserWhoLearns__ReasoningEffortLLM.md: routing/make_laddering.py scores the ladder from recorded sweeps with no API calls, charging a failed unit the start plus the top level

## History
- 2026-11-16 b19: created from the reasoning-effort economics paper
- 2026-11-17 b97: Sources line from the paper's code repo
- 2026-11-17 f-b97: the README result removed from the repo's Sources line (verifier b97, log 14135); it is now the finding laddering-matched-top-effort-cheaper
