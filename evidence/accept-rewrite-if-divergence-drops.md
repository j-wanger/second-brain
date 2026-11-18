---
name: Keep a spec rewrite only if re-sampled readings agree more
kind: technique
attached_to:
  - {to: find-ambiguity-by-divergent-readings, as: technique}
---
After a rewrite, re-sample and re-cluster programs; keep the rewrite only if example consistency rises, or ties with lower entropy; stop at entropy 0 and consistency 1, with at most 3 attempts.

## Sources
- notes/items/arxiv-org-abs-2505-07270.md: SpecFix specfix_repair, _clusters_solved, _clusters_improved
- notes/items/gh-msv-lab-specfix.md: the artifact repo's _clusters_improved, a greedy hill-climb with a deterministic fitness

## History
- 2026-11-16 b26: created from SpecFix
- 2026-11-16 b46: Sources line from the SpecFix repo
- 2026-11-18 b143: Sources line from the SpecFix repo study
- 2026-11-18 f-b143: msv-lab__SpecFix line removed (verifier b143, log 19341): the same repository's same claim is already cited on this item (gh-msv-lab-specfix)
