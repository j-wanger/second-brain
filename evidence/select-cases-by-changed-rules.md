---
name: Run only the eval cases that claim the changed rules
kind: technique
attached_to:
  - {to: validate-test-selection-against-full-suite, as: technique}
---
From the git diff between base and head, list the instruction rules that changed and run only the eval cases that declare those rules. Selection by declared coverage can miss a case that catches a change without claiming it.

## Sources
- notes/items/gh-jameskomo-config-drift-checker.md: tools/pr-impact.mjs; mutate.mjs records mutants "caught only by a case that does not claim it" (no count given)

## History
- 2026-11-16 b37: created from config-drift-checker
- 2026-11-19 b170: moved from cost-beside-accuracy to validate-test-selection-against-full-suite (consolidation): member of the new idea validate-test-selection-against-full-suite: a per-change selector of eval cases whose misses a mutant run records
