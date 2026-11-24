---
name: A grader's thresholds need a measured basis before reuse
aliases: [threshold provenance]
kind: principle
parent: null
theme: verification
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: check-the-scoring-instrument, type: overlaps, why: "shared: a grader can print a plausible number it has not earned; differs: that idea checks the grading code for silent failure, this one asks where its chosen constants came from"}
---
Do not take a grader's or detector's thresholds as truth: a constant chosen with no measurement shown needs a measured basis or recorded provenance before it is copied into another grader.

## Implementations
- notes/items/gh-arieslab-jnose.md: JNose's Verbose Test threshold of 30 statements and duplication at 3 statements are chosen constants with no measurement shown in the code (unmeasured)
- notes/items/gh-gmatht-pi-deadloop.md: of six hand-tuned loop detectors (Jaccard 0.85 over 4 turns, 10 repeated paragraphs), keep only the exact ones: identical call with full arguments, same path re-read with no edit between (unmeasured judgement)
- sources/repos/gmatht__pi-deadloop.md: the stuck-reasoning detector's Jaccard threshold is 0.85 in code and 0.75 in its own doc comment, with no measurement behind either (the case to avoid)

## History
- 2026-11-17 f-b70: created (verifier b70, log 10850): b70's store_gap said no idea states that a grader's thresholds need a measured basis before reuse, which makes the outcome new; the JNose line moved here from check-the-scoring-instrument
- 2026-11-17 b75: evidence attached from the agent-trace automata paper; statement unchanged
- 2026-11-17 b75: evidence attached from goose; statement unchanged
- 2026-11-17 b75: refined with pi-deadloop; statement unchanged
- 2026-11-17 b116: embedding-swap-at-fixed-cutoff (evidence+) attached from the Basic Memory repo note; statement unchanged
- 2026-11-17 b128: refined with the pi-deadloop repo study; statement unchanged
- 2026-11-23 b177: fixed-confidence-cutoff-split-models (evidence+) attached from gbrain; statement unchanged
- 2026-11-23 b180: hold-cutoff-raised-on-split-corpus (evidence+) attached from pi-warden (removal lens); statement unchanged
