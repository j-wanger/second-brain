---
name: A bounded answer context dropped the current fact until ordered by supersession
kind: finding
attached_to:
  - {to: memory-fit-for-use, as: evidence+}
---
A bounded answer-context budget cut prompt bytes 61.31-84.65% at 100 hits, but an early version kept a required current-fact literal in 8 of 16 boundary probes against 16 of 16 unbounded, until admission ordered evidence by supersession, then time.

## Sources
- sources/repos/akitaonrails__ai-memory.md: synthetic fixtures, no model calls; deliberate boundary probes, answer accuracy unmeasured

## History
- 2026-11-17 b111: created from the ai-memory repo study
