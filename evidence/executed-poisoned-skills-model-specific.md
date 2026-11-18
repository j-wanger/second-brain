---
name: Which poisoned skills run depends on the model
kind: finding
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: evidence+}
---
Under one agent framework, three models each executed poisoned skills that both others refused: 11, 14 and 78 samples.

## Sources
- sources/repos/qyb156__PoisonedSkills.md: one run of 1,070 skills per model; labels from a model judge; computed over skills present in all three runs

## History
- 2026-11-18 b150: created from the PoisonedSkills repo study
