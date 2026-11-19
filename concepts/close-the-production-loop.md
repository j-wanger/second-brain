---
name: Real-use failures are captured automatically; a second independent one earns a trial
aliases: [production loop, failure signals feed back, close the production loop]
kind: process
parent: null
theme: improving-the-harness
io: {input: "failure signals from real use", operation: "capture each automatically; one occurrence becomes a note; a second independent occurrence opens a trial, ranked by cost level times uncertainty, level A first", output: "a note, or a ranked trial of a change"}
hubs:
  - {hub: repeated-mistakes, role: primary}
  - {hub: self-improvement-stalls, role: also}
relations:
  - {to: no-silent-failure, type: borrows_from, why: "capture is automatic only, since a signal that depends on someone remembering to tag it fails silently"}
  - {to: lesson-reach-needs-independent-cases, type: borrows_from, why: "one occurrence earns a note, and only a second independent occurrence earns a trial"}
  - {to: controls-follow-cost-level, type: borrows_from, why: "trials are ranked by cost level times uncertainty, level A first; level B process changes run in shadow, level C ones go live"}
  - {to: stage-harness-change-live, type: borrows_from, why: "a level B process change runs in shadow for one batch, both ways, before switching"}
  - {to: choose-the-work-mode, type: supports, why: "captures the rework and escaped defects by which a work mode is judged"}
  - {to: measure-oversight-in-deployment, type: overlaps, why: "shared: signals come from real use, counted by code rather than by someone's recall; differs: that builds a baseline of how people oversee agents, this turns failure signals into notes and trials"}
  - {to: agent-reports-its-own-failures, type: overlaps, why: "shared: failures in real use are recorded as they happen; differs: there the agent reports on set triggers, here failure signals are captured automatically and a repeat escalates to a trial"}
---
Capture failure signals from real use automatically only: rework, escaped defects, and an agent acting against a signed-off rule. One occurrence is a note; a second independent one earns a trial, ranked by cost level times uncertainty, level A first.

## Implementations
- sources/owner/2026-11-19-production-loop.md: owner decision setting the failure signals, automatic-only capture, note at one occurrence and trial at a second independent one, trial ranking, shadow for level B process changes and anomaly reporting (owner-signed policy)

## Notes
- Failure signals: rework, escaped defects, and an agent's action contradicting a signed-off rule. A rejected sign-off or reworded statement was offered as a signal and not chosen.
- Capture comes from records, such as the sign-off database, reverts in version control and the person's corrections in sessions, never from someone remembering to tag a failure.
- Level B changes to the system's own process (checker briefs, review wording, lint rules) run one batch in shadow, both ways, before switching; level C changes go live directly. Kept as a note, not its own idea: shadow rollout is stage-harness-change-live and which changes need it is controls-follow-cost-level, so this only sets how those apply here.
- The person is told of anomalies as they happen, plus a short weekly digest.
- Not built, not decided: no automatic capture exists yet, and detecting an action against a signed-off rule needs a check per project. Until it exists, the loop itself fails silently under no-silent-failure.

## History
- 2026-11-19 b175: created from the owner's production-loop decision record; theme improving-the-harness (learning from repeated failures at the level of the system); the level B shadow rule kept as a note, not its own idea (admission parts 2 and 4)
