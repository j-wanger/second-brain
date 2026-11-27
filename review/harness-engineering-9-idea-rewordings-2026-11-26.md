# Harness engineering/9: faithful rewordings of its governing ideas (drafts for review, 2026-11-26)
Source: sources/owner/2026-11-26-walkthrough-harness-engineering-9-messages-and-notifications.md (owner answer "Agreed"), which replaced the universal idle-only peer delivery, the unconditional exactly-once delivery claim and the blanket alert and reconnect rules, keeping the owner's earlier redirect answer (sources/owner/2026-11-25-answer-interrupt-mode-is-steer-answered-a78835795993.md). These drafts only implement that answer, for actual conflicts only: four unsigned ideas, none with a direct record. Nothing is filed or applied: concepts/ and consumption/ are unchanged during the decision's review. Each statement is kept under the 40-word cap.

## busy-agent-input-steered-or-queued (no direct record, not yet covered by any agreed bundle; narrow conflict: never dropped, where an unsupported delivery is reported instead)
- Current statement: "Input sent to a working agent is steered into the running turn at a safe point, queued for after it, or redirects it keeping completed work, and never dropped, even when a steer fails."
- Draft wording (40 words): "Input sent to a working agent is steered into the running turn at a safe point, queued for after it, or redirects it keeping completed work. It is never silently dropped or replaced; unsupported or unknown delivery is reported honestly."
- Display name: "Input to a busy agent is steered, queued or redirects, never silently lost" (slug kept).
- Path at closeout: direct statement edit with a History line (the store's path for unsigned ideas), before the decision bundle is planned.

## deliver-messages-when-agent-idle (no direct record, not yet covered by any agreed bundle; conflict: universal idle-only peer delivery)
- Current statement: "When agents running at once can message each other, hold a message for a busy agent and deliver it as one batch once it is idle, so agents do not interrupt each other mid-task."
- Draft wording (34 words): "When agents running at once message each other, time delivery by what a message changes: routine peer updates can wait and arrive together, while a correction that invalidates current work may need prompt delivery."
- Display name: "Time peer messages by what they change" (slug kept).
- Path at closeout: direct statement edit with a History line (the store's path for unsigned ideas), before the decision bundle is planned.

## notify-owner-only-when-needed-or-ended (no direct record, not yet covered by any agreed bundle; conflict: only needed or ended, and no alert at all after a reconnect)
- Current statement: "An unattended agent should push to its owner only when it needs them or has ended. Dedupe alerts by event id, send none when replaying after a reconnect, and hold 'done' until child work settles."
- Draft wording (35 words): "Keep an unattended agent's notifications quiet: alert its owner when input is needed, work finishes or fails, or a significant blocker, risk or agreed milestone warrants it. Avoid repeat alerts; on reconnect, reconcile unresolved needs."
- Display name: "Notify an unattended owner when it matters" (slug kept).
- Path at closeout: direct statement edit with a History line (the store's path for unsigned ideas), before the decision bundle is planned.

## remind-holder-of-stalled-work (no direct record, not yet covered by any agreed bundle; narrow conflict: only while nothing moves, letting low-value activity hide a stall)
- Current statement: "Remind people about stalled work only when nothing on it has moved recently, and only the party who must act next. In one trial, reminders that ignored recent activity drew most of the rejections."
- Draft wording (36 words): "Remind whoever can act next on stalled work, using relevant activity, urgency and dependencies, and not people already progressing. Repeated low-value activity should not hide a real stall. In one trial, activity-blind reminders drew most rejections."
- Display name: "Remind whoever can act next" (slug kept).
- Path at closeout: direct statement edit with a History line (the store's path for unsigned ideas), before the decision bundle is planned.

## Compatible, unchanged
- steer-stalls-with-questions (no direct record): a can-supply claim; the decision keeps a focused question as one recovery option, not a required template.

## Closeout queue
- The reviewer accepted all four drafts as faithful (review/codex-review/harness-engineering-9-audit-2026-11-26.md); busy-agent-input-steered-or-queued, deliver-messages-when-agent-idle, notify-owner-only-when-needed-or-ended and remind-holder-of-stalled-work are queued for the theme closeout as direct statement edits with History lines (unsigned), before final bundling. steer-stalls-with-questions stays unchanged. Nothing is applied now.

## Closeout adjustment accepted by the reviewer: busy-agent-input-steered-or-queued
- Recorded statement (34 words): "Input to a busy agent is steered at a safe point, queued for after its turn, or redirects it preserving completed work. Never silently drop or replace it; report unsupported or unknown delivery honestly."
- Why: the accepted 40-word statement made the body 254 words against its 250-word cap; the reviewer supplied this replacement, keeping timing and honest reporting. The draft above stays as the reviewed history.

## Closeout adjustment accepted by the reviewer: remind-holder-of-stalled-work
- Recorded statement (36 words): "Remind whoever can act next on stalled work, using relevant activity, urgency and dependencies, and not people already progressing. Repeated low-value activity should not hide a real stall; in one trial, activity-blind reminders drew most rejections."
- Why: the accepted draft had three sentences against the two-sentence limit; joined with a semicolon, words unchanged. The draft above stays as the reviewed history.
