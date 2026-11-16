---
name: Pair a near-identical valid and wrong case in one fixture
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Put a near-identical pair in the test fixture, one acceptable and one a real gap, such as balance != 0 (equivalent for an unsigned value) beside balance >= 0 (wrong at zero), so the checker must tell them apart.

## Sources
- notes/items/gh-trailofbits-skills-tree-main-plugins-mutation-testing.md: eval on a 42-line crate, 29 mutants, 8 uncaught; one fixture and no ablation, as the authors say

## History
- 2026-11-16 b29: created from the Trail of Bits mutation-testing skill
