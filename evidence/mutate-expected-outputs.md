---
name: "Check a spec or test by mutating its expected outputs"
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
For each input-output case, make copies with the expected output mutated (integers shifted, booleans flipped, one array element added or removed, one character inserted). The unmutated case must verify; completeness is the share of mutated copies that fail.

## Sources
- notes/items/gh-microsoft-intent-formalization.md: FMCAD'24 eval_dafny_spec.py; unseeded, and a mutated output can still be valid when several answers are correct
- notes/items/arxiv-org-abs-2603-17150.md: the Intent Formalization paper defines soundness as accepting every correct test and completeness as failing on a mutated expected output, both needing only tests
- notes/items/arxiv-org-abs-2603-17150.md: the note applies it to generated tests: replace a test's expected value with a mutated one and check the test fails; a surviving assertion is weak (inferred, unmeasured)

## History
- 2026-11-16 b28: created, from intent-formalization
- 2026-11-17 b79: two Sources lines from the Intent Formalization paper
