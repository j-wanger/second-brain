---
name: Record output that cannot be applied or parsed as an error, not zero
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
When a patch does not apply or a file does not parse, record an error for that item, never a zero score, so measurement failures stay apart from real results.

## Sources
- notes/items/parsimony-lasu-dev.md: Parsimony applies each patch in memory with strict context checks
- notes/items/gh-metr-task-standard.md: the task driver splits grader stdout on a fixed separator and maps outcomes to named statuses (processFailed, noScore, scoreWasNaN); a non-zero exit or unparseable output never becomes a score
- notes/items/gh-jameskomo-config-drift-checker.md: tools/eval-classify.mjs; a run that ended on an API error scores null (ungraded), not 0
- notes/items/arxiv-org-abs-2608-11242.md: the probe silently drops unparseable answers from the rate; the note counts them as their own bucket (the case to avoid)
- sources/repos/La5u__Parsimony.md: missing or unparseable attempts are reported unknown, not zero-footprint, and absence from the resolved list never counts as failure (unmeasured)

## History
- 2026-11-16 b15: created from Parsimony
- 2026-11-16 b22: Sources line from the METR Task Standard
- 2026-11-16 b37: Sources line from config-drift-checker
- 2026-11-16 b42: source added from the side-constraint compaction paper
- 2026-11-17 b97: Sources line from the Parsimony repo study
