---
name: A rule re-sent every turn held; a rule given once faded
aliases: [rule placement, per-turn hook rule]
kind: finding
attached_to:
  - {to: memory-timing-schedule, as: evidence+}
---
A rule in a per-turn hook or the system prompt was followed in 30 of 30 turns; a rule given once fell to 2 to 4 of 10 later turns. An unmentioned skill was opened 0 times in 30.

## Sources
- notes/items/gh-garrytan-g-harness-evals.md: one coding agent; small counts; workplace tasks
- conflicts with: rule-reinjection-null-result
- sources/repos/garrytan__g-harness-evals.md: findings/rule-placement; 4 to 6 of 30 with no rule; the unmentioned skill worked on two other harnesses (30 of 30, 29 of 30), and naming it fixed one
- conflicts with: per-turn-rule-beat-startup-file

## History
- 2026-11-16 b9: created from g-harness-evals
- 2026-11-16 b44: conflicts-with line added for rule-reinjection-null-result (seatbelt's null result on rule re-injection)
- 2026-11-17 b126: Sources line added from the g-harness-evals repo study
- 2026-11-17 f-b126: conflicts with per-turn-rule-beat-startup-file (verifier b126 missed item): here a startup-file rule was followed in 30 of 30 turns, there a startup-file rule in 0 of 80
- 2026-11-19 b169: moved from keep-loaded-context-small to memory-timing-schedule (consolidation): arms are per-turn vs once placement, a schedule, not loaded size
