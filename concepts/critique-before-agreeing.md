---
name: Stress-test a person's idea before agreeing with it
aliases: [anti-sycophancy, critique first]
kind: principle
parent: null
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: independent-verifier, type: overlaps, why: "shared: a judgment should not simply ratify the work it judges; differs: here the work is the person's idea and the judge is the assistant they are talking to"}
---
An agent asked to weigh a person's idea, plan or opinion should stress-test it before affirming anything: find its weakest points, edge cases and blind spots first, and never agree by default.

## Implementations
- sources/repos/google__elephant-goldfish-model.md: the brainstorm skill defaults to stress-testing, bans praise and apologies when corrected, and spawns critics only after the user confirms a 2-3 sentence anchored hypothesis (unmeasured)

## History
- 2026-11-17 b129: created from the Elephant-Goldfish repo study; no idea covered an agent agreeing by default with the person it serves
