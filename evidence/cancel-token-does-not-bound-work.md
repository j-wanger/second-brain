---
name: "A cancel request does not bound the work it cancels"
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
A deadline that only sets a cancel flag stops work at its next check, which may never come, so abandoned calls pile up. Count calls running past their deadline; past a cap, route new ones to a killable path.

## Sources
- sources/repos/fallow-rs__fallow.md: in-process analyses that outlive their deadline are counted as abandoned; once the count saturates, later calls take the subprocess route until the orphaned work drains (unmeasured)

## History
- 2026-11-18 c: demoted from idea cancel-token-does-not-bound-work: Fails (4): 'a deadline that only sets a cancel flag' is a limit the work itself must honour; routing past a cap 'to a killable path' is how to make a stop limit actually held 'outside the agent'.
