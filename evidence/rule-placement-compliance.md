---
name: A rule re-sent every turn held; a rule given once faded
aliases: [rule placement, per-turn hook rule]
kind: finding
attached_to:
  - {to: memory-timing-schedule, as: evidence+}
  - {to: small-always-loaded-layer, as: evidence-}
---
A rule in a per-turn hook or the system prompt was followed in 30 of 30 turns; a rule given once fell to 2 to 4 of 10 later turns. An unmentioned skill was opened 0 times in 30.

## Sources
- notes/items/gh-garrytan-g-harness-evals.md: one coding agent; small counts; workplace tasks
- conflicts with: rule-reinjection-null-result

## History
- 2026-11-16 b9: created from g-harness-evals
- 2026-11-16 b44: conflicts-with line added for rule-reinjection-null-result (seatbelt's null result on rule re-injection)
