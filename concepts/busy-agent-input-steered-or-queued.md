---
name: Input to a busy agent is steered, queued or redirects, never silently lost
aliases: [steer or queue, mid-turn input delivery, redirect mode]
kind: pattern
parent: null
theme: harness-engineering
hubs:
  - {hub: work-split-across-agents, role: primary}
relations:
  - {to: deliver-messages-when-agent-idle, type: contrasts, why: "that one times peer messages by what they change; this one gives each accepted input an accountable path (steer, queue or redirect)"}
---
Input to a busy agent is steered at a safe point, queued for after its turn, or redirects it preserving completed work. Never silently drop or replace it; report unsupported or unknown delivery honestly.

## Implementations
- sources/repos/K9i-0__ccpocket.md: source of the steer-or-queue-never-drop technique; no separate instance
- sources/repos/Xpropel__Pi-Remote.md: remote messages wait in an extension buffer; turn end releases steer items, the settled event releases follow-ups, and release stops at the first item not yet due, so order holds (unmeasured)
- sources/repos/agentclientprotocol__agent-client-protocol.md: a prompt sent during active work is held and inserted in order, never rejected; the request is acknowledged only when the message is inserted, with a message id (spec rule, unmeasured)
- sources/repos/cyrusagents__cyrus.md: when a steer-only backend rejects a mid-turn comment because the turn just ended, the comment falls back to a fresh resume turn instead of being dropped (unmeasured)
- sources/repos/langchain-ai__open-swe.md: follow-ups and event notes wait in a thread inbox read before each model call; they stay owed until the run confirms the call went ahead, so a run that ends first leaves them for the next (unmeasured)
- sources/repos/langchain-ai__open-swe.md: an explicit mention interrupts the current run, while untagged follow-ups and automation notifications enqueue behind it (unmeasured)
- sources/repos/omnara-ai__omnara.md: input to a busy agent is queued for new work or steered in at the next model call ahead of queued input; at most 50 pending, with subagent and process notices exempt (unmeasured)
- bound: sources/repos/NousResearch__hermes-agent.md: a gateway steer missing its window returns rejected, never queued (unmeasured)
- bound: sources/repos/openclaw__openclaw.md: a steer past its 120-second deadline is requeued only if proven unconsumed, else not replayed; another person's steer can act with the turn owner's permissions, so an option queues it under its sender (unmeasured)
- sources/repos/qybaihe__mu.md: peer messages steered into sub-agents after their last turn re-woke finished ones; one report became an 'Acknowledged' line, another ran 3 extra rounds; fix: an inbox released only at turn ends with tool calls (the case to avoid)
- sources/repos/eous__turnstone-memory.md: messages over 2000 characters or with attachments skip the steer queue for a fresh turn; on the fold path, operator text after tool results lands inside the last tool_result, which a vendor guide says reads as injected (unmeasured)
- bound: sources/web/developers-openai-com-api-reference-resources-realtime-client-events.md: in OpenAI's Realtime API, user speech can be set to cancel the in-flight response, and truncating unplayed audio deletes its server-side transcript, so new input aborts the output rather than being steered or queued (unmeasured)

## History
- 2026-11-17 f-b97: created (verifier b97, log 14120): steering input into the running turn is what deliver-messages-when-agent-idle forbids, so steer-or-queue-never-drop could not be its technique; new idea under work-split-across-agents with a contrasts relation
- 2026-11-17 b108: Implementations line from the Pi-Remote repo
- 2026-11-17 b111: refined with the Agent Client Protocol repo study; statement unchanged
- 2026-11-17 b121: Implementations line from the Cyrus repo study; statement unchanged
- 2026-11-18 b137: refined with the open-swe repo study (inbox); statement unchanged
- 2026-11-18 b137: refined with the open-swe repo study (urgency routing); statement unchanged
- 2026-11-18 b145: refined with the Omnara repo study; statement unchanged
- 2026-11-23 b181: bound line from the Hermes Agent repo study (a late gateway steer is rejected to the caller, not queued); statement unchanged
- 2026-11-23 b181: bound line from the OpenClaw repo study (replay only a provably unconsumed steer; steering by a non-owner); steer-skips-unstarted-tool-tail attached as technique; statement unchanged
- 2026-11-23 b181: bound line from the mu repo study (a final turn is not a safe point to steer into); statement unchanged
- 2026-11-24 b182: refined with the turnstone-memory repo study (steer channel fidelity limits and placement); statement unchanged
- 2026-11-24 f-b181: verifier b181 (log 23303): mu line changed from bound to the case to avoid: steering after the last turn is steering at an unsafe point, and the inbox fix realizes the idea; statement unchanged
- 2026-11-24 f-b182: verifier b182 (log 23342): turnstone-memory line scoped to the fold path, where the source places the tool_result folding; statement unchanged
- 2026-11-24 b183: mid-task-goal-additions-mostly-lost (evidence-) attached from InterventionBench, statement unchanged, since the study did not compare steering with queueing the change after the turn; queue-interrupts-inside-call-block (technique) attached from AsyncLM; bound line from OpenAI's Realtime API reference
- 2026-11-25 b191: statement and name add a third delivery mode, redirect (generation restarts with completed work kept), per owner answer interrupt-mode-is-steer (c); redirect-restarts-turn-keeping-work attached as technique from the Hermes Agent repo study (note item 19)
- 2026-11-26 harness-engineering closeout: statement and name replaced per the owner's walkthrough answer on harness-engineering/9 (sources/owner/2026-11-26-walkthrough-harness-engineering-9-messages-and-notifications.md); reviewer-accepted wording (review/harness-engineering-9-idea-rewordings-2026-11-26.md); unsigned, so a direct edit
- 2026-11-26 harness-engineering closeout: metadata aligned with the approved harness-engineering decisions (review/harness-engineering-closeout-metadata-2026-11-26.json): relation why (to deliver-messages-when-agent-idle)
- 2026-11-26 harness-engineering closeout: statement punctuation or length adjusted to meet lint (at most two sentences; body cap), same meaning as the reviewer-accepted draft; for the reviewer's check
- 2026-11-26 harness-engineering closeout: the previous adjustment replaced; statement now the accepted wording minus "sent" and "running", with the two sentences joined (36 words), so the body meets its 250-word cap (the accepted 40 words give 254); "queued for after it" and "honestly" kept; for the reviewer's decision
- 2026-11-26 harness-engineering closeout: statement replaced with the reviewer's 34-word wording, which keeps timing and honest reporting within the 250-word body cap
