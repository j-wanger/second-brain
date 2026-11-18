---
name: A description-only skill scan missed nearly every poisoned skill
kind: finding
attached_to:
  - {to: vet-skill-by-full-content, as: evidence+}
---
A fixed-rule scanner reading only skill descriptions missed 98.1% of 1,070 poisoned skills; scanning the full skill and its accompanying files cut misses to 13.5%.

## Sources
- sources/repos/qyb156__PoisonedSkills.md: the project's own regex detector, not every scanner; no false-positive rate on benign skills reported

## History
- 2026-11-18 b150: created from the PoisonedSkills repo study
- 2026-11-18 f-b150: verifier b150 (log 20059): moved from pin-installed-agent-tooling, whose pinning, date cutoff and install scripts a scanner's miss rate does not bear on, to the new idea vet-skill-by-full-content; statement unchanged
