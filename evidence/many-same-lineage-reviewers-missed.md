---
name: Seven reviewers of one lineage missed the same ordering bug
kind: finding
attached_to:
  - {to: union-of-checkers-catches-more, as: evidence+}
  - {to: same-model-swarms-fail-together, as: evidence+}
---
A harness that loaded 37 skills and spawned 17 agents, 7 of them code reviewers, missed that a passcode email went out before payment; the authors read it as extra reviewers not helping when they share one wrong assumption.

## Sources
- notes/items/surgehq-ai-blog-benchmarking-coding-agent-harnesses.md: Compound Engineering run; one observed example; the shared lineage is the note's inference from the plugin's dispatch config; cross-family review untested

## History
- 2026-11-16 b54: created from Surge AI's harness benchmark
