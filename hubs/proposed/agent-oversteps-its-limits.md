---
type: problem
name: agent oversteps its limits
---
When a limit on what an agent may do (publish, spend, undo its own work, hand off to the owner) is held only by an instruction or by a check the agent can skip, the agent acts past it and the act cannot be taken back.

## Ideas that would sit under it
- guard-the-boundary-out-of-reach: a guard on an irreversible action runs before it and out of the actor's reach
- limits-outside-the-agent: budget and stop switch held by something the agent cannot change
- restraint-needs-a-missing-permission: agents ignore restraint rules given as text, so restraint is held by a missing permission
- guard-fails-closed: a guard that cannot compute what to check blocks instead of passing

## Checked against

Closest existing hub, agent-changes-what-steers-it: "When an agent can change state that later steers it (memory, files, its own schedule), one bad write or runaway loop keeps acting after the moment that caused it, with nothing outside to stop or undo it." That failure is state that steers later behaviour; a skipped publication check or an ignored instruction to withdraw does not change what steers the agent, it is one act past a limit. repeated-mistakes ("repeats the same mistake") also does not fit: the act need not be repeated.

## History
- 2026-11-16 b7: proposed from the Git hook frameworks comparison
- 2026-11-16 b7: restraint-needs-a-missing-permission added (RepoComplianceBench)
- 2026-11-16 b8: guard-fails-closed added (ggshield pre-push reference)
