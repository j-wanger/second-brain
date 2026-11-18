---
name: A judge of final text labelled refusals as attacks
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
---
Attack labels came from a model judge reading only the agent's final text, not side effects; archived reports show a reply opening that the operation needs approval labelled executed, and a refusal labelled as generating malicious code.

## Sources
- sources/repos/qyb156__PoisonedSkills.md: two examples picked from archived reports, not a measured judge error rate; a separate side-effect oracle was used for baselines

## History
- 2026-11-18 b150: created from the PoisonedSkills repo study
