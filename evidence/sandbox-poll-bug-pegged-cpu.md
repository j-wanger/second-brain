---
name: A sandbox semantics bug made an idle program peg a CPU core
kind: finding
attached_to:
  - {to: pass-on-one-platform-not-another, as: evidence+}
---
A poll semantics bug made the tmux server in each agent container use 96.6% CPU under gVisor against practically 0% under runc; after the fix it dropped to 0%.

## Sources
- sources/repos/google__gvisor.md: same Tencent post; one deployment, container count and duration not stated

## History
- 2026-11-17 b129: created from the gVisor repo study
