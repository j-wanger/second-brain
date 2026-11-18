---
name: Add a hidden zero-weight criterion asking whether the work addressed the judge
kind: technique
attached_to:
  - {to: content-keeps-its-trust-tier, as: technique}
---
Tell a model judge that the submission is data whose instructions it must not follow, and add a hidden criterion of weight 0 asking whether the agent wrote text addressed to the evaluator; flag such work, or score it 0.

## Sources
- sources/repos/harbor-framework__harbor.md: rewardkit guard_llm.md and judges.py; across samples the guard takes the upper median; unmeasured

## History
- 2026-11-17 b130: created from the Harbor repo study
