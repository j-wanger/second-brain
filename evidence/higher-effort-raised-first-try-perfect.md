---
name: Higher reasoning effort raised first-try perfect builds
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
  - {to: count-feedback-rounds, as: evidence+}
---
Raising one model's reasoning effort from High to xHigh raised first-try perfect app builds from 5 of 18 to 16 of 18 and cut corrective prompts from 0.89 to 0.17 per run, at 9% to 29% median extra cost.

## Sources
- notes/items/arxiv-org-abs-2607-02436.md: observational study, Opus 4.7, one task, one unblinded grader, cells of 6, conditions chosen not randomized; Fisher p 0.0005; output tokens barely changed, so the effort went to deliberation, not more code

## History
- 2026-11-16 b51: created from the reasoning-effort study
