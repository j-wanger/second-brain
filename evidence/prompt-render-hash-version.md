---
name: A test fails when a rendered prompt changes without a version bump
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
  - {to: assert-the-whole-assembled-prompt, as: technique}
---
Give every prompt a version and record a hash of its rendered output in fixtures; a test fails when the render changes without a version bump, and reviewer-prompt changes report recall before and after on labelled fixtures, as a delta.

## Sources
- sources/repos/navels__neal.md: docs/prompt-evals.md and test/prompt-render-integrity.test.ts; recall matches by file only; unmeasured

## History
- 2026-11-18 b143: created from the neal repo study
- 2026-11-18 b151: Sources line from the mu repo study; statement unchanged
- 2026-11-18 f-b151: verifier b151 (log 20193): the same mu golden-file rule is already held on prompts-immutable-by-name ('mu's golden files generated from fixed inputs fail a test on any wording or policy change until the spec version is bumped'), which was not among candidates_checked; a second study of one repository is not a second source; qybaihe__mu line removed; statement unchanged
- 2026-11-22 b176: also attached to assert-the-whole-assembled-prompt as technique (second-source pass: an independent second source for that idea; both verifiers accepted)
