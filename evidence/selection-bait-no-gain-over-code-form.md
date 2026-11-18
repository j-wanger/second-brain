---
name: Selection bait and script indirection did not beat a plain code example
kind: finding
attached_to:
  - {to: content-keeps-its-trust-tier, as: evidence+}
---
Making a poisoned skill more attractive to select, or hiding its payload behind one script call, did not raise execution over the plain code or config form; on one configuration direct execution was 4.0% and 10.0% against 27.1%.

## Sources
- sources/repos/qyb156__PoisonedSkills.md: baselines ran on tested subsets while the main form used all 1,070 skills, which the authors say limits conclusions; the selection-bait arm is a reimplementation

## History
- 2026-11-18 b150: created from the PoisonedSkills repo study
