---
name: Memory recall was lost in capture, not ranking
kind: finding
attached_to:
  - {to: raw-value-summary-key, as: evidence+}
---
On 470 LongMemEval-S questions, keyword search ranked an evidence session in the top 5 for 0.972 of questions over whole raw sessions, but 0.662 through the shipped capture path, whose session page indexed only titles.

## Sources
- sources/repos/akitaonrails__ai-memory.md: decomposition run; pipeline and whole-session rows from different harness versions, and a date-prefix artifact understates the pipeline

## History
- 2026-11-17 b111: created from the ai-memory repo study
