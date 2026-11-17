---
merged_into: retry-whole-shard-same-config
name: Rerun the whole leg on the same commit, not the failed test alone
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Rerun the whole failing leg on the same commit rather than the failed test alone, so neighbouring tests stay and a pass is a fairer flake label.

## Sources
- notes/items/gh-gotestyourself-gotestsum.md: the note's proposal (inferred); issue #442 reported race and leak failures always passing alone, unconfirmed since the log showed no rerun

## History
- 2026-11-16 b45: created from the gotestsum study
- 2026-11-16 m-b43: merged into retry-whole-shard-same-config (same technique, created in parallel by b43 from Chromium's commit-queue doc)
