---
name: In single-author ContinuityBench, interruption cut average success from 41.7% to 28.0%, and a summary-only handoff beat summary plus full history in 11 of 18 settings
kind: finding
attached_to:
  - {to: score-resumption-after-handoff, as: evidence+}
  - {to: share-full-traces-between-agents, as: mixed}
---
ContinuityBench interrupts tau-bench, AppWorld and TerminalBench runs at controlled points: interruption cut average task success from 41.7% to 28.0%, and a structured-summary handoff beat summary plus full action history in 11 of 18 benchmark, model and interruption settings.

## Sources
- sources/web/icml-cc-virtual-2026-68364.md: single author; only the conference page was read; the successor resumes from the live environment state rather than a frozen repo

## History
- 2026-11-24 b189: created from the ContinuityBench conference page, against score-resumption-after-handoff and share-full-traces-between-agents
