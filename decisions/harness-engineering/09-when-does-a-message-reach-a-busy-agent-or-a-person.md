---
id: harness-engineering/9
theme: harness-engineering
question: When does a message reach a busy agent or a person?
principle: 'Deliver messages when recipients can use them: to a busy agent at a safe point or queued, never dropped; to a person, only when the agent needs them or ends.'
check: 'Send a message to a running agent mid-tool-call, at turn end and after the run ends, send two peer messages while it works, then replay a recorded run log (with a duplicate event, a reconnect and a stopped detector) through the notifier; if the platform owns delivery, run this against the platform. PASS: every agent message arrives exactly once and in order, at a safe point or as the next turn, the peer messages arrive together when it is idle, the stop switch works without the agent reading any message, person alerts fire only on needs-you events (permission, question, plan ready), end and the stopped detector, duplicates and reconnect replays send nothing, and reminders go only to the holder of idle work. PARTIAL: one timing drops or duplicates a message, or one alert rule fails. GAP: input during a turn is lost, stopping depends on the agent reading a message, or alerts fire on routine progress.'
status: proposed
ideas:
- busy-agent-input-steered-or-queued
- deliver-messages-when-agent-idle
- notify-owner-only-when-needed-or-ended
- remind-holder-of-stalled-work
- steer-stalls-with-questions
loose: []
from:
- harness-engineering/11
- harness-engineering/12
audit: passes
---
**Default:** Deliver messages when recipients can use them: to a busy agent at a safe point or queued, never dropped; to a person, only when the agent needs them or ends. Peer messages wait until the recipient agent is idle and arrive as one batch, and a stop or budget signal is an outside switch under [decision: "Where do the agent's restraints, budget, stop switch and authority ceiling live?"], never a message. A steer to a stalled run arrives at the decision point where it stalled (a plateau or a claimed limit) and can be an answer-free question rather than more information. Deduplicate person alerts by event id, send none when replaying after a reconnect, hold a done alert until child work settles, and remind only whoever holds work idle past a set time. A stopped guard or detector counts as needing a person: [decision: "How does the harness supervise the guards, detectors and processes around a running agent?"] takes precedence over this alert filter.
**Why:** Idle-time delivery keeps agents from interrupting each other mid-task, and a steer that arrives as the turn ends is lost unless it falls back to a queued turn. In one trial reminders that ignored recent activity drew most of the rejections. Answer-free questions at five decision points steered GPU-kernel agents against an agent equipped with reference material (one run per arm, expert human steerer).
**Changes when:** The sender must interrupt now (an explicit mention, an urgent correction): abort the run and recheck state before injecting, rather than waiting for a safe point. No expert steerer is available: a human-free question bank was designed but not run, so test it before relying on stall questions. None known yet for the person-alert rules.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
