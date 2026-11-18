---
name: A cancel request does not bound the work it cancels
aliases: [cooperative cancellation, abandoned calls]
kind: principle
parent: null
hubs:
  - {hub: agent-oversteps-its-limits, role: primary}
relations:
  - {to: working-time-limit-needs-clock-limit, type: supports, why: "both: a nominal limit does not bound the resource actually used; there clock time, here work left running after its deadline"}
  - {to: descendant-holds-the-handle, type: supports, why: "both: work outlives the caller that started it, so whatever supervises must count what is still running"}
status: dropped
demoted_to: cancel-token-does-not-bound-work
---
A deadline that only sets a cancel flag stops work at its next check, which may never come, so abandoned calls pile up. Count calls running past their deadline; past a cap, route new ones to a killable path.

## Implementations
- sources/repos/fallow-rs__fallow.md: in-process analyses that outlive their deadline are counted as abandoned; once the count saturates, later calls take the subprocess route until the orphaned work drains (unmeasured)

## History
- 2026-11-17 b125: created from the fallow repo study
- 2026-11-18 c: demoted to technique cancel-token-does-not-bound-work on limits-outside-the-agent: Fails (4): 'a deadline that only sets a cancel flag' is a limit the work itself must honour; routing past a cap 'to a killable path' is how to make a stop limit actually held 'outside the agent'.
