---
name: A description-only skill scan missed nearly every poisoned skill
kind: finding
attached_to:
  - {to: pin-installed-agent-tooling, as: evidence+}
---
A fixed-rule scanner reading only skill descriptions missed 98.1% of 1,070 poisoned skills; scanning the full skill and its accompanying files cut misses to 13.5%.

## Sources
- sources/repos/qyb156__PoisonedSkills.md: the project's own regex detector, not every scanner; no false-positive rate on benign skills reported

## History
- 2026-11-18 b150: created from the PoisonedSkills repo study
