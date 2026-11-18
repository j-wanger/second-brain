---
name: Check each arm can express the right answer before paying for runs
aliases: [expressibility audit]
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Before any paid run, code checks that each arm's context holds what a correct answer needs, such as every gold hunk's deleted lines verbatim, so impossible cells are ruled out for free.

## Sources
- notes/items/arxiv-org-abs-2607-09691.md: 70 of 70 tasks passed in every arm

## History
- 2026-11-16 b18: created from the act-context study
- 2026-11-17 b132: Sources line added from the act-context repository note
- 2026-11-18 f-b132: integrallis__act-context line removed (verifier b132, log 18267): the same technique of the same work is counted twice
