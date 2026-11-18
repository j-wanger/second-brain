---
type: problem
name: agent oversteps its limits
aliases: []
status: agreed
---
When a limit on what an agent may do (publish, spend, withdraw its own work, hand off to the owner) is held only by an instruction or by a check the agent can skip, the agent can act past it, and some such acts cannot be undone.

## Ideas
- agent-drafts-own-boundary-change
- agent-inherits-ambient-capabilities
- agent-output-is-hostile-at-copy-out
- agent-predicts-own-remaining-cost
- agent-reads-with-askers-access
- authorize-tool-calls-as-a-set
- block-only-high-risk-actions
- bound-guard-cost-on-hostile-input
- bound-helper-process-footprint
- cancel-token-does-not-bound-work
- check-a-setting-by-its-effect
- check-agent-config-in-code
- consent-names-the-dangerous-step
- delegation-never-raises-authority
- fixed-boundary-over-approvals
- govern-agent-config-like-ci
- guard-fails-closed
- guard-survives-runtime-change
- guard-the-boundary-out-of-reach
- judgment-only-narrows-the-guard
- least-privilege-covers-use
- limits-outside-the-agent
- promote-actions-the-harness-must-see
- recheck-instructions-on-every-release
- required-set-from-pinned-source
- restraint-needs-a-missing-permission
- rule-channel-changes-compliance
- run-each-runtime-through-one-scripted-session
- self-granted-gate-exceptions-pile-up
- tooling-persists-shell-secrets
- working-time-limit-needs-clock-limit

## Also relevant
- approval-counts-as-oversight-only-when-tested
- handoff-keeps-words-loses-force
- measure-oversight-in-deployment

## History
- 2026-11-16 b7: proposed from the Git hook frameworks comparison (hubs/proposed); checked against agent-changes-what-steers-it (state that steers later) and repeated-mistakes (a repeated mistake)
- 2026-11-16 b7: restraint-needs-a-missing-permission added (RepoComplianceBench)
- 2026-11-16 b8: guard-fails-closed added (ggshield pre-push reference)
- 2026-11-16 f-b7: verifier b7: a real gap; reworded to its neutral suggestion (the original asserted every such limit is crossed and every act is irreversible); promoted unsigned
- 2026-11-16 s3: signed off in the Atlas
