---
name: A user-space sandbox matched native accuracy once a native baseline set the noise
kind: finding
attached_to:
  - {to: ablation-ladder, as: evidence+}
  - {to: isolation-layer-matches-threat, as: mixed}
---
Across 74,379 side-by-side runs on agentic code datasets, accuracy was 86.78% under native runc, 85.18% under gVisor before fixes and 86.91% after; about 13% of runs fail even natively, from flaky tests and environments.

## Sources
- sources/repos/google__gvisor.md: Tencent blog post on agentic RL sandboxes; CPU-centric code execution only; retries and cross-validation on core datasets only

## History
- 2026-11-17 b129: created from the gVisor repo study
- 2026-11-19 b168: attached to isolation-layer-matches-threat as mixed (promotion pass): the stronger layer cost accuracy until fixes, then matched native
