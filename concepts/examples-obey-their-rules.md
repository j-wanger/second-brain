---
name: Examples in a prompt must obey the rules beside them
aliases: [examples teach more than prose, worked examples follow their own rules]
kind: principle
parent: vary-repeated-context
theme: context-engineering
hubs:
  - {hub: repeated-mistakes, role: primary}
relations:
  - {to: match-instruction-form-to-failure, type: overlaps, why: "shared: how an instruction is written decides whether it holds; differs: this one is an example contradicting the rule it sits beside"}
---
Applied to worked examples in a prompt: agents copy an example more closely than the prose around it, so an example that breaks a rule teaches breaking it. Each example follows the rules it sits beside.

## Implementations
- sources/repos/EveryInc__compound-engineering-plugin.md: a skill-writing lesson from confirmation evals states that agents copy examples more closely than prose and requires worked examples to follow their own rules (unmeasured)

## History
- 2026-11-17 b93: created from the compound-engineering plugin repo study; child of vary-repeated-context, which states the general imitation of patterns in context but only for repeated action-observation pairs
