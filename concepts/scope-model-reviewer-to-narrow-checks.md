---
name: Give a model reviewer narrow checks, not open review
aliases: [narrow review bot, checklist reviewer]
kind: principle
parent: null
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations: []
---
Scope a model code reviewer to narrow, named checks rather than an open request to review everything.

## Implementations
- notes/items/arxiv-org-abs-2604-03196.md: a study of review bots on agent pull requests closes with practitioner advice to give review bots narrow checks rather than general review (unmeasured; the study's own comment-quality measure is a keyword proxy)
- sources/repos/VirtusLab__orca.md: each reviewer prompt's closing line states what it should not review, to keep reviewers out of each other's territory and avoid duplicate findings (design record, unmeasured)

## History
- 2026-11-17 f-b83: created (verifier b83, missed, log 12746): b83's store_gap said no idea covers scoping a model reviewer to narrow checks, which makes the outcome new, not none; unmeasured practitioner advice; placed in unchecked-verdicts
- 2026-11-17 f-b108: refined with Orca's negative-scope closing line, moved from path-scoped-reviewer-rules (verifier b108, log 15403); statement unchanged
