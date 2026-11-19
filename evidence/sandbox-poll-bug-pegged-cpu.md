---
name: A sandbox semantics bug made an idle program peg a CPU core
kind: finding
attached_to:
  - {to: pass-on-one-platform-not-another, as: evidence+}
  - {to: isolation-layer-matches-threat, as: evidence+}
---
A poll semantics bug made the tmux server in each agent container use 96.6% CPU under gVisor against practically 0% under runc; after the fix it dropped to 0%.

## Sources
- sources/repos/google__gvisor.md: same Tencent post; one deployment, container count and duration not stated

## History
- 2026-11-17 b129: created from the gVisor repo study
- 2026-11-19 b168: attached to isolation-layer-matches-threat as evidence+ (promotion pass): a user-space kernel's semantics bug, the compatibility cost
