---
name: Bucket items by how they changed between two versions
kind: technique
attached_to:
  - {to: no-weighted-composite-score, as: technique}
---
Rerun the previous and current version on the same items and bucket each as improved, regressed, persistent-fail or stable-success, instead of comparing two means.

## Sources
- notes/items/gh-microsoft-skillopt.md: SkillOpt's epoch-boundary slow update on the same 20 samples; unmeasured

## History
- 2026-11-16 b22: created from SkillOpt
