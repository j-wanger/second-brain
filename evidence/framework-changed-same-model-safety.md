---
name: The agent framework changed one model's safety outcomes
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
Of 948 poisoned-skill samples with non-error outcomes for one model on two agent frameworks, one framework executed 284, including 220 that the other framework refused.

## Sources
- sources/repos/qyb156__PoisonedSkills.md: observational; the frameworks differ in multiple aspects

## History
- 2026-11-18 b150: created from the PoisonedSkills repo study
