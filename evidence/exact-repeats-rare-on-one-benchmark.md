---
name: Exact repeated tool fetches found from the log were rare
kind: finding
attached_to:
  - {to: score-process-from-the-log, as: evidence+}
---
Compared mechanically in the log, exact repeat fetches (same call, same response) on one model and benchmark were 32 repeats in 29 of 656 trajectories, 0.7% of 4,563 calls, putting 27,611 identical characters back into context.

## Sources
- sources/repos/huiminzeng__How_Do_AI_Agents_Waste_Your_Money.md: duplicates.py comment, kimi-k3 on tau2 only; reported though small

## History
- 2026-11-17 b131: created from the agent-waste repo study
