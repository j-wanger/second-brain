---
name: Gate a model's merge resolution with structural checks before writing it
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Check a model resolver's merge answer for leftover markers, parse failure, lost one-sided lines, duplicates and dangling names; label it PROVEN, VERIFIED or REFUSED, and never write a refused answer, so the file stays conflicted.

## Sources
- sources/repos/Ataraxy-Labs__weave.md: crates/weave-cli/src/land.rs; the README says the labels are per-file merge checks, not proof of cross-file or runtime correctness

## History
- 2026-11-17 b88: created from the weave repo copy
