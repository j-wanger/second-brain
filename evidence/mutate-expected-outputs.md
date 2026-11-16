---
name: "Check a spec or test by mutating its expected outputs"
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
For each input-output case, make copies with the expected output mutated (integers shifted, booleans flipped, one array element added or removed, one character inserted). The unmutated case must verify; completeness is the share of mutated copies that fail.

## Sources
- notes/items/gh-microsoft-intent-formalization.md: FMCAD'24 eval_dafny_spec.py; unseeded, and a mutated output can still be valid when several answers are correct

## History
- 2026-11-16 b28: created, from intent-formalization
