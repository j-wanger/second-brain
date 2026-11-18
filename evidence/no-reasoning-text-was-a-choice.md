---
name: Turns with no reasoning text still billed reasoning tokens
kind: finding
attached_to:
  - {to: returned-reasoning-may-not-be-the-chain, as: evidence+}
---
On one benchmark, 59% of one model's turns (1% on another) had no reasoning text yet billed 1 to 5 reasoning tokens: it chose not to. Thinking turns fell from 100% at round 1 to 8% by round 16.

## Sources
- sources/repos/huiminzeng__How_Do_AI_Agents_Waste_Your_Money.md: TAXONOMY.md, kimi-k3, 2,139 trajectories over four benchmarks; the note warns per-state counts not conditioned on round are confounded

## History
- 2026-11-17 b131: created from the agent-waste repo study
