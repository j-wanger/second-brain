---
name: Fast test sample fixed per agent, random across agents
status: dropped
kind: technique
attached_to:
  - {to: vary-noise-sources-across-repeats, as: technique}
---
Run a 1% or 10% test sample by default, fixed per agent so a regression shows cleanly, random across machines so coverage accumulates. Not a merge gate: at 10% it misses a given test nine times in ten.

## Sources
- notes/items/anthropic-com-engineering-building-c-compiler.md: the --fast default against time blindness; the merge-gate limit is the note's arithmetic

## History
- 2026-11-16 b32: created from the C compiler post
- 2026-11-16 f-b32: dropped (verifier b32, log 4249): holding a test sample fixed per agent for regression detection does not carry out vary-noise-sources-across-repeats (estimator variance); no idea covers selecting checks per change
