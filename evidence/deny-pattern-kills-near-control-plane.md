---
name: Deny pattern kills when the agent shares a host with its control plane
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
When the agent's shell shares a container with the agent server, a pre-tool hook denies pkill, killall and kill of 1 or -1, so the agent must signal one exact process and cannot take down the control plane.

## Sources
- sources/repos/KaituoZhang__AsynCodeBench.md: core/control_plane_guard.py (unmeasured)

## History
- 2026-11-17 b97: created from the AsynCodeBench repo study
