---
name: "Count self-claimed fixes as open until a rescan"
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Count an issue the agent marks fixed or false positive as still open until an independent rescan confirms it. Waiving an issue then widens a lenient-strict score gap instead of raising the score.

## Sources
- notes/items/gh-peteromallet-desloppify.md: verified_strict score mode; not run
- sources/repos/peteromallet__desloppify.md: policy/core.py verified_strict counts fixed and false_positive as failures beside open and wontfix; not run

## History
- 2026-11-16 b69: created from Desloppify
- 2026-11-18 b149: Sources line from the Desloppify repo study
