---
name: Grade arm contamination by strength of trace evidence
kind: technique
attached_to:
  - {to: verify-arm-isolation, as: technique}
---
To find runs whose arm received context it should not have, search trajectories for traces of it and grade each hit by evidence strength: path seen plus invocation, partial invocation, or metadata only.

## Sources
- notes/items/gh-benchflow-ai-skillsbench.md: SkillsBench skill-pollution trial summary

## History
- 2026-11-16 b31: created from the SkillsBench repo
- 2026-11-19 b169: moved from check-the-scoring-instrument to verify-arm-isolation (consolidation): member of the new idea verify-arm-isolation
