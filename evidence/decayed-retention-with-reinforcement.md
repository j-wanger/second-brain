---
name: Decay memory retention by age, renew it by distinct reads
kind: technique
attached_to:
  - {to: note-is-a-bet, as: technique}
---
Score retention as salience times exponential age decay (0.02 per day, about a 35-day half-life) plus a read term growing with reads and distinct readers, decaying since last read; below 0.20 an item goes cold, deleted after 180 days.

## Sources
- sources/repos/akitaonrails__ai-memory.md: ai-memory decay.rs defaults (unmeasured)

## History
- 2026-11-17 b111: created from the ai-memory repo study
