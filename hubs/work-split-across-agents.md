---
type: problem
name: work split across agents
aliases: []
status: proposed
---
When work is split across several agents, their changes conflict or overwrite each other, they interrupt each other mid-task, or the split costs more without a better result.

## Ideas
- agent-as-tool-or-handoff-by-turn-owner
- agent-per-working-copy
- budget-risk-factors-per-task
- busy-agent-input-steered-or-queued
- cap-parallel-agents-at-the-constraint
- concurrent-agents-conflict-through-reads
- coordinate-for-agent-death
- deliver-messages-when-agent-idle
- discount-restated-contributions
- fan-out-only-for-separable-work
- merge-gate-placement-by-merge-rate
- parallel-tasks-collide-in-shared-files
- recheck-staleness-under-the-claim
- shared-roster-lets-agents-pick-roles
- shared-view-ranking-steers-contribution
- shared-work-view-carries-coordination

## Also relevant
- delegation-never-raises-authority
- record-actor-of-every-action

## History
- 2026-11-16 f-b43: accepted from hubs/proposed (verifier b43, hub proposal): parallel-tasks-collide-in-shared-files and fan-out-only-for-separable-work fail by splitting work, which neither missing-information nor wasted-model-calls covers; verifier's neutral wording drops 'than one agent would for less success', which holds only for bounded tasks; unsigned
- 2026-11-16 f-fix-b51: sentence widened to cover agents interrupting each other mid-task (verifier fix-b51, log 8256), so deliver-messages-when-agent-idle fits the hub it was moved to; unsigned
