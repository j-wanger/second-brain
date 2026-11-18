---
name: Turns with no reasoning text billed only an empty block
kind: finding
attached_to:
  - {to: returned-reasoning-may-not-be-the-chain, as: evidence-}
---
On one benchmark, 59% of one model's turns (1% on another) returned no reasoning text and billed only 1 to 5 tokens, an empty thinking block's overhead: the model chose not to reason, so the text matched the bill.

## Sources
- sources/repos/huiminzeng__How_Do_AI_Agents_Waste_Your_Money.md: TAXONOMY.md, kimi-k3, 2,139 trajectories over four benchmarks; the note warns per-state counts not conditioned on round are confounded

## History
- 2026-11-17 b131: created from the agent-waste repo study
- 2026-11-18 f-b131: now evidence- on returned-reasoning-may-not-be-the-chain, not evidence+; name and statement say the empty text matched what was billed, and the round-decay observation is dropped from the statement as a separate result (verifier b131, log 18132)
