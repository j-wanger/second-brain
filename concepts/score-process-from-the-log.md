---
name: Score how an agent worked from its log, beside whether it succeeded
aliases: [process defects, execution quality, trajectory scorecard]
kind: principle
parent: null
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: count-feedback-rounds, type: overlaps, why: "shared: a final pass hides how costly the path to it was; differs: that counts correction rounds with a user, this scores waste and loops read from the agent's own log"}
  - {to: cost-beside-accuracy, type: supports, why: "process defects such as duplicate steps are where extra cost shows"}
---
Two runs with the same outcome can differ a lot in waste and looping. Score process defects from the agent's log, such as duplicate or unused steps, beside the outcome, as a diagnostic, not a replacement for outcome grading.

## Implementations
- notes/items/arxiv-org-abs-2605-20251.md: ProcCtrlBench defines 11 process defects in four groups (context, tool use, workflow, tool ecosystem) detected from logs of 11 agent and model pairs
- sources/repos/agentclientprotocol__agent-client-protocol.md: tool-call events carry the programmatic tool name beside the display title, so evals can count which tools an agent used without parsing titles (unmeasured)

## History
- 2026-11-17 b76: created from ProcCtrlBench; overlaps count-feedback-rounds on what an outcome hides
- 2026-11-17 b79: agents-quit-early-or-repeat-failed-action (evidence+) attached from the METR time horizon paper; statement unchanged
- 2026-11-17 f-b99: rebuild-conversation-by-prefix-dedup detached (verifier b99, log 14378); statement unchanged
- 2026-11-17 b111: refined with the Agent Client Protocol repo study; statement unchanged
- 2026-11-17 b132: count-repeat-calls-reset-on-mutation (technique) attached from the dokimi repository; statement unchanged
