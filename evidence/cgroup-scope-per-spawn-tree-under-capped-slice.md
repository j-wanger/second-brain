---
name: Put each agent spawn tree in its own cgroup scope under one capped slice
kind: technique
attached_to:
  - {to: bound-helper-process-footprint, as: technique}
---
Put every agent-influenced spawn tree in its own cgroup v2 scope, and all scopes under one slice capped at 80% of host RAM, so many scopes at 65% each cannot jointly exceed the host; the kernel enforces both.

## Sources
- sources/repos/kirodotdev__KiroCrew.md: resource-protection.md, sandbox_slice.py applied at gateway startup; memory.max with swap off plus a pids cap on the slice; unmeasured

## History
- 2026-11-23 b181: created from the KiroCrew repo study
