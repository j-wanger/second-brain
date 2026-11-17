---
name: A denial with reason and next step beat a generic denial
kind: finding
attached_to:
  - {to: feedback-names-the-failure, as: evidence+}
  - {to: enforce-advice-at-action-points, as: evidence+}
---
With the same enforcement engine, a generic denial led to 27 of 114 violations being handled right, a denial with reason and next step to 86. Without feedback it detected 75.4%, but only 31.4% of detections led to compliance.

## Sources
- notes/items/gh-eunomia-bpf-actplane.md: ActPlane paper feedback ablation; same synthetic benchmark

## History
- 2026-11-16 b45: created from the ActPlane study
