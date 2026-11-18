---
name: A denial tells the agent how to ask for the permission
kind: technique
attached_to:
  - {to: agent-drafts-own-boundary-change, as: technique}
---
A denied request returns a machine-readable body with next steps: read a local skill, submit the narrowest proposal, wait for approval and reload, retry. A rejection reason and the checker's verdict come back, so the agent revises and resubmits.

## Sources
- sources/repos/NVIDIA__OpenShell.md: policy_local.rs agent guidance and next_steps; policy advisor skill with a long-poll wait endpoint (default 60s, clamped 1 to 300) and the reviewer's reason plus prover verdict returned; unmeasured
- sources/repos/antfu__dev-container.md: a shipped skill tells the denied agent to do the task another way, never retry a reshaped path, and ask the user to change the secret's rules if it must be allowed (unmeasured)

## History
- 2026-11-17 b100: created from the OpenShell repo study
- 2026-11-17 f-b113: Sources line from the dev-container repository, moved from retry-only-on-the-cause (verifier b113, log 15957)
- 2026-11-18 b149: Sources line from the pi-hooks repo study
- 2026-11-18 f-b149: verifier b149 (log 19953): prateekmedia__pi-hooks line moved to feedback-names-the-failure; the block reason names the level and a rerun setting for the user; pi-hooks has no proposal, approval or resubmission step, so it does not carry out the proposal-channel technique; statement unchanged
