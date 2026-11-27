---
name: Notify an unattended owner when it matters
aliases: [push notification rules, owner alerts, needs-you events]
kind: pattern
parent: null
theme: harness-engineering
hubs:
  - {hub: missing-information, role: primary}
relations:
  - {to: deliver-before-the-human-acts, type: overlaps, why: "shared: both time what reaches a person around when they act; differs: that one bounds the agent's latency, this one picks which events interrupt the owner"}
  - {to: remind-holder-of-stalled-work, type: overlaps, why: "shared: interrupt a person only when needed; differs: this one picks which of an unattended agent's events reach its own owner, that one which person a service reminds about stalled work"}
  - {to: turn-end-is-not-work-end, type: overlaps, why: "shared: a finished turn does not mean finished work, so done waits for pending work; differs: this one picks which events reach the owner, that one keeps the session alive"}
---
Keep an unattended agent's notifications quiet: alert its owner when input is needed, work finishes or fails, or a significant blocker, risk or agreed milestone warrants it. Avoid repeat alerts; on reconnect, reconcile unresolved needs.

## Implementations
- notes/items/gh-k9i-0-ccpocket.md: pushes only needs-you (permission request, question, plan ready), ended and goal-transition events; dedupes by tool-use id; a first snapshot after reconnect never notifies (unmeasured)
- notes/items/gh-k9i-0-ccpocket.md: a 'done' push is held while background sub-agents run and released after 2 s idle; shells and monitors do not hold it (unmeasured)
- notes/items/gh-hkuds-nanobot.md: a second model call decides whether a background result is worth telling the user about (unmeasured)
- notes/items/gh-tiann-hapi.md: HAPI relays a locally running coding agent's approval prompts, prompts and steering to the owner's phone through a hub (unmeasured)
- notes/items/gh-agentclientprotocol-agent-client-protocol.md: session state is running, requires_action or idle plus a list of live background work; a permission request blocking foreground work flips it to requires_action
- notes/items/gh-manaflow-ai-cmux.md: at Stop, pending background tasks or crons mark the session work-pending instead of idle, suppressing the done ping and the later idle reminder (unmeasured)
- sources/repos/KKKKhazix__agent-autoloop.md: questions and notices interrupt the person, so send them only when needed, written for someone who sees neither the code nor the round: what happened, impact, what to do (unmeasured)
- sources/repos/MarioMagdy__foreman.md: the orchestrator asks the owner only for a gate or a decision outside the standing rules, since each answered question is a new turn that re-reads the whole conversation (unmeasured)
- +6 more like these: notes/items/gh-manaflow-ai-cmux.md; notes/items/gh-xpropel-pi-remote.md; sources/repos/OrchestratorInc__agent-orchestrator.md; sources/repos/asheshgoplani__agent-deck.md; sources/repos/githubnext__gh-cao.md; sources/repos/tiann__hapi.md
- notes/items/gh-manaflow-ai-cmux.md: cmux routes attention across parallel agent sessions with three hook-fed categories: permission requests always ring, turn-complete by policy, idle reminders only when no work is pending; the body is the last assistant message (unmeasured)
- notes/items/gh-xpropel-pi-remote.md: Pi-Remote's relay pushes only turn done, turn error and dialog waiting; an aborted turn or a settle with zero observed messages sends nothing, and a waiting inbox entry is never evicted (unmeasured)
- sources/repos/OrchestratorInc__agent-orchestrator.md: worker reports are typed: needs-input and stuck go to the orchestrator at once, done waits a 5 minute settlement window, others batch for up to 1 hour (unmeasured)
- sources/repos/asheshgoplani__agent-deck.md: a supervisor's replies are parsed by tier: NEED or urgent lines reach the user now and are retired after 3 unanswered cycles, info lines go to a digest, status lines stay local (unmeasured)
- sources/repos/githubnext__gh-cao.md: an efficiency agent may file an issue only for a recommendation with a conservative expected gain of at least 10 percent and a named verification metric; otherwise noop, never a routine or healthy-status report (unmeasured)
- sources/repos/tiann__hapi.md: an opt-in contract has each agent end its final answer with one status line (done, blocked, needs_review, needs_decision, failed, stalled) for notification triage (unmeasured)

## History
- 2026-11-16 f-b45: created (verifier b45, missed, logs 6629 and 6630): the resolver's store_gap said no idea covers when an unattended agent interrupts its owner, which makes it new; placed in missing-information as the closest hub; hub proposal owner-attention-misspent written
- 2026-11-16 b60: refined with nanobot; statement unchanged
- 2026-11-17 b69: refined with HAPI; statement unchanged
- 2026-11-17 b72: refined with the Agent Client Protocol spec; statement unchanged
- 2026-11-17 f-b69: HAPI line removed (verifier b69, log 10694): relaying every prompt and approval to a phone is remote control, not a rule on when to notify; statement unchanged
- 2026-11-17 b83: filtered-reminders-cut-overdue-time and unfiltered-reminders-drew-negative-verdicts (evidence+) and remind-the-holder-once (technique) attached from the Nudge paper; statement unchanged
- 2026-11-17 b85: refined with cmux (attention categories; done held while background work is pending); statement unchanged
- 2026-11-17 b85: refined with Pi-Remote; statement unchanged
- 2026-11-17 f-b83: filtered-reminders-cut-overdue-time, unfiltered-reminders-drew-negative-verdicts and remind-the-holder-once moved to the new idea remind-holder-of-stalled-work (verifier b83, logs 12722, 12723, 12725): a service reminding people about stalled pull requests is not an unattended agent interrupting its owner; statement unchanged
- 2026-11-17 b97: idle-signal-before-background-work-ended (evidence+) attached from ccpocket; statement unchanged
- 2026-11-17 b97: refined with agent-autoloop; statement unchanged
- 2026-11-17 b99: refined with the foreman repo study; statement unchanged
- 2026-11-17 b101: refined with the agent-orchestrator report service; statement unchanged
- 2026-11-17 f-b115: agent-deck supervisor tier line moved here from tier-turns-before-waking (verifier b115); statement unchanged
- 2026-11-17 f-b121: overlaps relation to turn-end-is-not-work-end (verifier b121, log 16854); statement unchanged
- 2026-11-17 b128: refined with the Central Agentic Ops repo study; statement unchanged
- 2026-11-18 b159: Implementations line from the HAPI repo study; statement unchanged
- 2026-11-18 b159: second Implementations line from the HAPI repo study; statement unchanged
- 2026-11-18 f-b159: verifier b159 (log 21227): sources/repos/tiann__hapi.md permission-relay line removed: relaying prompts and approvals to a remote client is remote control, not a rule on when to notify (verifier b69 log 10694, removed in f-b69 log 11474); statement unchanged
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
- 2026-11-26 harness-engineering closeout: statement and name replaced per the owner's walkthrough answer on harness-engineering/9 (sources/owner/2026-11-26-walkthrough-harness-engineering-9-messages-and-notifications.md); reviewer-accepted wording (review/harness-engineering-9-idea-rewordings-2026-11-26.md); unsigned, so a direct edit
