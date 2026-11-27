---
name: "Read how an agent worked from its log, beside the outcome"
aliases: [process defects, execution quality, trajectory scorecard]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: count-feedback-rounds, type: overlaps, why: "shared: a final pass hides how costly the path to it was; differs: that counts correction rounds with a user, this scores waste and loops read from the agent's own log"}
  - {to: cost-beside-accuracy, type: supports, why: "process defects such as duplicate steps are where extra cost shows"}
---
Two runs with the same outcome can differ in waste and looping. Process signals in the agent's log, such as duplicate or unused steps, can diagnose beside the outcome; repeated reads or calls are clues, not proof of waste.

## Implementations
- notes/items/arxiv-org-abs-2605-20251.md: ProcCtrlBench defines 11 process defects in four groups (context, tool use, workflow, tool ecosystem) detected from logs of 11 agent and model pairs
- sources/repos/agentclientprotocol__agent-client-protocol.md: tool-call events carry the programmatic tool name beside the display title, so evals can count which tools an agent used without parsing titles (unmeasured)
- sources/repos/huiminzeng__How_Do_AI_Agents_Waste_Your_Money.md: waste is content removable without losing useful work; restatement, duplicate fetches and padding are reported as strict waste, apart from detours that were reasonable exploration (unmeasured)
- sources/repos/open-compass__AgentCompass.md: rule-based analyzers mark a sample a badcase when identical tool calls (same name and arguments) run more than 5 steps in a row, and flag outputs truncated by stop reason (unmeasured)
- sources/repos/sarkar-dipankar__grite-corpus.md: records the pre-PR coordination process of concurrent coding agents (claims, locks, edits, dependencies) as an append-only event log, since PR-level telemetry cannot show it (unmeasured)
- bound: sources/repos/letta-ai__letta-leaderboard.md: a leaderboard grader zeroes a correct answer when the log shows the wrong tools (any call when the answer was in context, no archival search when it had to search), so process replaces outcome grading (unmeasured)

## History
- 2026-11-17 b76: created from ProcCtrlBench; overlaps count-feedback-rounds on what an outcome hides
- 2026-11-17 b79: agents-quit-early-or-repeat-failed-action (evidence+) attached from the METR time horizon paper; statement unchanged
- 2026-11-17 f-b99: rebuild-conversation-by-prefix-dedup detached (verifier b99, log 14378); statement unchanged
- 2026-11-17 b111: refined with the Agent Client Protocol repo study; statement unchanged
- 2026-11-17 b131: Implementations line from the agent-waste repo study; exact-repeats-rare-on-one-benchmark attached
- 2026-11-17 b132: count-repeat-calls-reset-on-mutation (technique) attached from the dokimi repository; statement unchanged
- 2026-11-18 b145: refined with the AgentCompass repo study; statement unchanged
- 2026-11-18 b154: Implementations line from the grite-corpus repo study; statement unchanged
- 2026-11-18 f-b138: bound line from the letta-leaderboard repo study (verifier b138, log 18898), in place of the dropped technique zero-correct-answer-on-wrong-tools
- 2026-11-27 evaluation closeout: statement and display name revised per evaluation/3 (sources/owner/2026-11-27-walkthrough-evaluation-3-measurement-and-reporting.md; review/evaluation-3-idea-rewordings-2026-11-27.md); Atlas recording at the evaluation theme closeout.
