---
name: A denial tells the agent how to ask for the permission
kind: technique
attached_to:
  - {to: agent-drafts-own-boundary-change, as: technique}
---
A denied request returns a machine-readable body with next steps: read a local skill, submit the narrowest proposal, wait for approval and reload, retry. A rejection reason and the checker's verdict come back, so the agent revises and resubmits.

## Sources
- sources/repos/NVIDIA__OpenShell.md: policy_local.rs agent guidance and next_steps; policy advisor skill with a long-poll wait endpoint (default 60s, clamped 1 to 300) and the reviewer's reason plus prover verdict returned; unmeasured

## History
- 2026-11-17 b100: created from the OpenShell repo study
