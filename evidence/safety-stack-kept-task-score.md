---
name: A coding-agent safety stack left task success unchanged
kind: finding
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: evidence+}
---
A full safety stack (command classifier, immutable files, deterministic guardrails, security prompt) scored 17/20 on LiveCodeBench, the same as the plain harness.

## Sources
- notes/items/arxiv-org-abs-2606-19380.md: 20 problems only

## History
- 2026-11-17 b73: created from ClayBuddy; the agent ran freely inside the guards
- 2026-11-17 f-b73: verifier b73 (log 11195): moved from fixed-boundary-over-approvals to guard-the-boundary-out-of-reach; the stack has no human approvals and is per-action checks out of the agent's reach; statement unchanged
- 2026-11-18 b135: Sources line from the ClayBuddy repo study; statement unchanged
- 2026-11-18 f-b135: kenneth-ge__claybuddy line removed (verifier b135, log 18572): the repo study restates the paper's 17/20 result already cited, so one study was counted twice
