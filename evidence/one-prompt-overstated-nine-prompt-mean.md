---
name: One chosen prompt scored well above the nine-prompt mean
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
  - {to: score-under-meaning-preserving-changes, as: evidence+}
---
On last letter with one model, a single chosen prompt scored 78.00 against 70.07 averaged over 9 prompts with 0-shot CoT, and 57.33 against 44.64 with 1-shot CoT.

## Sources
- sources/repos/appier-research__structure-gen.md: updates.md; one task, one model, scores read by an LLM answer parser; 1-shot examples used 2-word names against 4-word tests, a confound the authors flag

## History
- 2026-11-17 b114: created from the structure-gen repo study
- 2026-11-19 b170: also attached to score-under-meaning-preserving-changes as evidence+ (consolidation): one fixed wording against the mean over 9 hand-written prompt variants shows a single wording misstates accuracy, the comparison score-under-meaning-preserving-changes names; prompt-level spread keeps it on small-gaps-need-intervals
