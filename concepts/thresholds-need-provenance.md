---
name: A grader's thresholds need a measured basis before reuse
aliases: [threshold provenance]
kind: principle
parent: null
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: check-the-scoring-instrument, type: overlaps, why: "shared: a grader can print a plausible number it has not earned; differs: that idea checks the grading code for silent failure, this one asks where its chosen constants came from"}
---
Do not take a grader's or detector's thresholds as truth: a constant chosen with no measurement shown needs a measured basis or recorded provenance before it is copied into another grader.

## Implementations
- notes/items/gh-arieslab-jnose.md: JNose's Verbose Test threshold of 30 statements and duplication at 3 statements are chosen constants with no measurement shown in the code (unmeasured)

## History
- 2026-11-17 f-b70: created (verifier b70, log 10850): b70's store_gap said no idea states that a grader's thresholds need a measured basis before reuse, which makes the outcome new; the JNose line moved here from check-the-scoring-instrument
