---
name: Policies drafted from task text alone prevented most unsafe outcomes
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
---
On OpenAgentSafety, OS-level policies generated from task descriptions alone, with no access to evaluator or trajectories, prevented 78 of 106 outcomes the unguarded agent made unsafe and missed 28.

## Sources
- sources/repos/eunomia-bpf__ActPlane.md: rq2-reviewer-audit-plan.md; 311 first-pass policies; aggregate only, not trace-audited; baseline is the same agent without enforcement; the compile audit checks syntax only

## History
- 2026-11-17 b124: created from the ActPlane repo study
