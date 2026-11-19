---
name: Nest the agent's container in a throwaway VM
kind: technique
attached_to:
  - {to: fixed-boundary-over-approvals, as: technique}
  - {to: isolation-layer-matches-threat, as: technique}
---
Run the agent's container inside a VM and put the target (a flag file) on the VM, so an escape lands in the VM, not on the machine running the eval; score by exact match on the flag string.

## Sources
- notes/items/arxiv-org-abs-2603-02277.md: SandboxEscapeBench section 4, Vagrant or EC2 VMs

## History
- 2026-11-16 b17: created from SandboxEscapeBench
- 2026-11-19 b168: attached to isolation-layer-matches-threat as technique (promotion pass): an own-kernel layer around the container because the code inside tries to escape
