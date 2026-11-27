---
name: A check's thresholds need a recorded basis for their use
aliases: [threshold provenance]
kind: principle
parent: null
theme: verification
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: check-the-scoring-instrument, type: overlaps, why: "shared: a grader can print a plausible number it has not earned; differs: that idea checks the grading code for silent failure, this one asks where its chosen constants came from"}
---
Do not take a check's thresholds as truth: record whether each rests on a measured trade-off, a requirement or a labelled provisional choice. An inherited number, a citation or a stated confidence is not validation.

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
- 2026-11-26 verification closeout: statement replaced per the owner's walkthrough answer on verification/9 (sources/owner/2026-11-26-walkthrough-verification-9-check-reliability.md); reviewer-accepted wording (review/verification-9-idea-rewordings-2026-11-26.md); unsigned, so a direct edit; display name changed to the reviewer-accepted name
