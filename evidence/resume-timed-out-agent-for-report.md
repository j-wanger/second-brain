---
name: Resume a timed-out agent once, only for its final report
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
An agent killed at its timeout is resumed once with an instruction to stop and give its final report, limited to 6 turns, so its findings are not lost.

## Sources
- notes/items/gh-caoshiyi-eat.md: EAT agent_team/launch_team.sh

## History
- 2026-11-16 b53: created from EAT
- 2026-11-19 b168: attached to size-the-step-cap as technique (promotion pass): recovering a final report from a run stopped at its limit
- 2026-11-19 f-b168: verifier b168 (log 22440): detached from size-the-step-cap: recovering output after a stop does not size the cap; stays on persist-state-before-context-loss
