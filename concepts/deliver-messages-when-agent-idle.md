---
name: Time peer messages by what they change
aliases: [agent inbox, batched delivery at idle]
kind: pattern
parent: null
theme: harness-engineering
hubs:
  - {hub: work-split-across-agents, role: primary}
relations:
  - {to: busy-agent-input-steered-or-queued, type: contrasts, why: "that one gives each accepted input to a busy agent an accountable path (steer, queue or redirect); this one times peer messages by what they change"}
  - {to: single-writer-agents, type: overlaps, why: "shared: several agents working at once must not disrupt each other's work; differs: that one makes responsibility for each change explicit, this one times messages by what they change"}
---
When agents running at once message each other, time delivery by what a message changes: routine peer updates can wait and arrive together, while a correction that invalidates current work may need prompt delivery.

## Implementations
- notes/items/gh-sisyphuslabs-dori-superagent.md: send() checks the target pane's state; a busy pane's messages queue in an inbox and flushInbox() delivers them as one batch when idle (unmeasured)
- notes/items/gh-bloopai-vibe-kanban.md: Vibe Kanban queues one follow-up per session in memory and runs it when the execution ends, but a new message silently replaces the earlier one (the case to avoid)
- notes/items/gh-tiann-hapi.md: the note proposes the opposite for a tester and builder: steer the running builder mid-turn instead of waiting for the turn to end (unmeasured; HAPI does not test whether steering helps)
- notes/items/gh-manaflow-ai-cmux.md: cmux queues agent-to-agent messages; a hook wakes an idle session and a prompt-submit hook attaches the queue at the next turn, so messages cannot land in a draft the human is typing (unmeasured)
- sources/repos/OrchestratorInc__agent-orchestrator.md: messages arriving during an active provider turn are queued and sent together as one input when the turn completes (unmeasured)
- sources/repos/championswimmer__pi-subagent-manager.md: detached child results wait until no detached agent, nested ones included, is running, then one message starts a single main-agent turn; one automatic turn is reserved at a time (unmeasured)
- sources/repos/asheshgoplani__agent-deck.md: the supervisor prompt lets it answer only sessions in waiting status and never send messages to running sessions (prompt rule, unmeasured)
- sources/repos/opendev-to__opendev.md: mailbox drained once per loop run, not mid-loop (unmeasured)

## History
- 2026-11-16 b47: created from the dori-superagent study; no idea covered when messages between concurrent agents are delivered; placed under missing-information, the closest hub
- 2026-11-16 f-b47: resolved as partial (verifier b47, log 6989): overlaps relation mirrored on single-writer-agents; primary hub moved from missing-information (agents interrupting each other is not missing information) to work-split-across-agents, the closest hub; that hub's sentence does not yet name interruptions
- 2026-11-16 b66: refined with Vibe Kanban; statement unchanged
- 2026-11-17 b69: refined with HAPI; statement unchanged
- 2026-11-17 b72: refined with Claude Code agent teams docs; statement unchanged
- 2026-11-17 f-b72: verifier b72 (log 11112): agent-teams mailbox line removed; write-before-counted delivery is not idle-time batching; moved to message-ledger-before-delivery
- 2026-11-17 b85: refined with cmux; statement unchanged
- 2026-11-17 b97: steer-or-queue-never-drop (technique) attached from ccpocket; statement unchanged
- 2026-11-17 b101: refined with the agent-orchestrator chat queue; statement unchanged
- 2026-11-17 f-b97: steer-or-queue-never-drop detached (verifier b97, log 14120): mid-turn steering is the opposite of this idea; it now sits on busy-agent-input-steered-or-queued, with a contrasts relation; statement unchanged
- 2026-11-17 b118: refined with the pi-subagent-manager repo study; statement unchanged
- 2026-11-17 b120: blocking-inbox-tool (technique) attached from the CooperBench repo study; statement unchanged
- 2026-11-17 f-b115: agent-deck supervisor waiting-only rule added (verifier b115 missed item); statement unchanged
- 2026-11-18 b147: refined with the OpenDev repo study; statement unchanged
- 2026-11-26 harness-engineering closeout: statement and name replaced per the owner's walkthrough answer on harness-engineering/9 (sources/owner/2026-11-26-walkthrough-harness-engineering-9-messages-and-notifications.md); reviewer-accepted wording (review/harness-engineering-9-idea-rewordings-2026-11-26.md); unsigned, so a direct edit
- 2026-11-26 harness-engineering closeout: metadata aligned with the approved harness-engineering decisions (review/harness-engineering-closeout-metadata-2026-11-26.json): relation why (to single-writer-agents); relation why (to busy-agent-input-steered-or-queued)
