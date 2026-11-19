---
name: Pin a task's gold answer to a date when it comes from a live source
aliases: [time-anchored gold answers, answer drift]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: ground-truth-unknown, role: primary}
relations: []
---
When a task's answer comes from a live source, pin it with a cutoff date, a bundled snapshot or immutable IDs. Otherwise the gold answer drifts and the checker fails an agent that correctly finds newer information.

## Implementations
- sources/repos/benchflow-ai__skillsbench.md: a task whose answer comes from a live source must name a cutoff date, bundle a snapshot or use immutable IDs, or the checker fails an agent that correctly finds newer information (unmeasured)

## History
- 2026-11-17 f-fix-b119: created from the SkillsBench repo study (verifier fix-b119, log 17054: no idea covered gold answers that drift with calendar time, so the outcome is new; the line on measure-checker-on-a-panel is removed)
