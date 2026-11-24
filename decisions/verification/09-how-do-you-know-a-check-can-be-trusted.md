---
id: verification/9
theme: verification
question: How do you know a check can be trusted?
principle: Trust a check only as far as it has been scored on labelled accept and reject cases in the setup it runs in, and re-score it when that setup changes.
check: 'For each automated check that passes, fails or skips work (verifier, test suite, model judge, test selector), inspect: (1) a dated score on a labelled panel with valid alternatives to accept and wrong candidates to reject, newer than the last change to its model, prompt, transport or inputs, with each threshold citing a measurement or source; (2) for any selector or skip mechanism, replay evidence of misses against the full suite and a scheduled full-suite run. PASS: (1) current and (2) present where applicable. PARTIAL: (1) exists but predates the last setup change, or a threshold cites no basis. GAP: no labelled-panel score, or a selector skips tests with no replay evidence and no full suite behind it.'
status: proposed
ideas:
- measure-checker-on-a-panel
- remeasure-checker-on-change
- behaviour-coverage-against-intent
- thresholds-need-provenance
- approximate-toward-the-cheap-error
- validate-test-selection-against-full-suite
loose: []
from:
- verification/12
audit: passes
---
**Default:** Trust a check only as far as it has been scored on labelled accept and reject cases in the setup it runs in, and re-score it when that setup changes. Score it on a panel holding valid alternatives it must accept and wrong candidates it must reject, and give each threshold a measured basis or recorded source. A check that skips or waives work is trusted to skip only as far as its misses are measured: a test selector skips only where replayed history shows rare misses against the full suite, which still runs behind it, while a label that only informs may under-flag. Whether a trusted check is kept, demoted or retired by use follows [decision: "When is a check or exception entry reworded, demoted or retired?"].
**Why:** A checker's measured error holds only for the setup it was measured on, and a suite can score well on a proxy and still check little (one cited suite had 100% coverage and a 4% mutation score). A check that skips work lets a real failure through when it misses, while an informing label's miss costs little.
**Changes when:** None known yet.

## History
- 2026-11-24: v2 (owner shape, FRAMEWORK §8d); refuting check: passes
