---
name: About half of instruction-file policies are checkable by the OS
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
---
Of 1,361 policies from 64 repositories' agent instruction files, 17% needed judgment only, and about 45% were checkable at the operating-system level: 29% single-action, 16% cross-event.

## Sources
- notes/items/gh-eunomia-bpf-actplane.md: ActPlane paper corpus study

## History
- 2026-11-16 b45: created from the ActPlane study
