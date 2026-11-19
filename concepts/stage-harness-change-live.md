---
name: Put a harness change live in stages, with a way back
aliases: [shadow rollout, staged rollout and rollback]
kind: process
parent: null
theme: improving-the-harness
io: {input: an accepted harness change, operation: "run it in shadow beside the current version, promote it on real-session numbers, watch a guard metric and roll back on regression", output: "the change active, or rolled back"}
hubs:
  - {hub: self-improvement-stalls, role: primary}
relations:
  - {to: select-changes-with-the-deployed-agent, type: overlaps, why: "shared: a change is confirmed by the deployed agent's own runs; differs: that one says whose runs pick a change, this one how an accepted change goes live and comes back out"}
  - {to: compare-like-windows, type: supports, why: "promotion on live numbers compares windows that must be alike"}
---
Put a harness change live in stages: run it in shadow, logged while the current version acts, promote it only on numbers from real sessions, and roll back when a guard metric such as corrections or tool errors worsens.

## Implementations
- notes/items/gh-icyaaaww-dsh-soul.md: an adopted change goes live as shadow, is promoted after verification on real tasks, and rolls back when corrections, incomplete turns or tool errors rise (unmeasured)

## History
- 2026-11-19 b168: created by the promotion pass (theme gap: staged rollout and rollback) from unmeasured techniques filed under six ideas; no stored finding measures a rollback catching a regression
