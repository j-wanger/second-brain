---
name: "Score recovery where the fault fired, reporting the rest"
kind: technique
attached_to:
  - {to: plant-a-fault-to-run-the-recovery-path, as: technique}
---
After a fault-injection run, check the trace for a fault event and mark untriggered cases. An exposed-case recovery score answers a narrower question; report untriggered cases and overall outcomes beside it.

## Sources
- sources/web/arxiv-2608-06790.md: AgentChaos, injecting faults at the LLM API layer of multi-agent systems

## History
- 2026-11-24 b184: created; require-the-arm-fired states a specific two-arm, 2-of-3-runs rule this source does not give, so a separate technique on plant-a-fault-to-run-the-recovery-path
- 2026-11-27 evaluation closeout: statement and display name revised per evaluation/9 (sources/owner/2026-11-27-walkthrough-evaluation-9-recovery-and-handoff.md; review/evaluation-9-idea-rewordings-2026-11-27.md); Atlas recording at the evaluation theme closeout.
