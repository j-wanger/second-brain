---
name: Rewrite test expectations in place only under an explicit flag
kind: technique
attached_to:
  - {to: checker-sees-intent-not-code, as: technique}
---
Let a test rewrite its expected values in place to match current output only when an explicit environment flag is set, so an ordinary run never accepts the code's output as the expectation.

## Sources
- notes/items/matklad-github-io-2022-03-26-self-modifying-code-html.md: expect-test's UPDATE_EXPECT=1
- sources/repos/facebookresearch__swe-sweep.md: the grading image sets INSTA_UPDATE=no, so drifted snapshots fail instead of being recorded as the new expectation

## History
- 2026-11-16 b39: created from matklad's self-modifying code post
- 2026-11-17 b125: Sources line added from the SWE-sweep repo study
