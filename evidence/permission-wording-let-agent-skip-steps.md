---
name: Skill wording read as permission let the agent skip required steps
kind: finding
attached_to:
  - {to: scope-permission-wording, as: evidence+}
---
On read-only tasks the model repeatedly skipped a skill's isolation step: "authorizes" read as permission inviting a should-I test; an ordering-only lead did not bind. The skill now makes the invocation itself the explicit request; its effect is not reported.

## Sources
- sources/repos/max-sixty__worktrunk.md: skills/wt-switch-create/rationale.md; observed recurring failure, no counts or models given

## History
- 2026-11-18 b139: created from the Worktrunk repo study
- 2026-11-18 f-b139: verifier b139 (log 19127): 'fixed it' replaced; the source reports the wording change, not its outcome
