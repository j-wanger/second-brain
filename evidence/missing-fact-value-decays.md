---
name: "A missing fact loses value as the agent commits to actions"
kind: finding
attached_to:
  - {to: ask-before-acting-when-ambiguous, as: evidence+}
---
Its value falls as the agent commits actions that depend on it. Goal facts lost value fast, and in one study a very late fact did worse than none.

## Sources
- notes/items/arxiv-org-abs-2605-07937.md: give goal-like context (intent, what done means) at the start; input-like context (file locations, example data) can wait for a request (the note's inference)

## History
- 2026-11-18 c: demoted from idea missing-fact-value-decays: A measured result ('in one study a very late fact did worse than none'), opening 'Applied to when a missing fact arrives'; it supports raising the gap 'before acting' as ask-before-acting-when-ambiguous says.
