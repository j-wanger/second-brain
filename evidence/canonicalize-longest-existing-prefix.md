---
name: Contain a not-yet-existing path by canonicalising its existing prefix
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
To check that a write target stays inside an allowed directory, canonicalise the longest existing prefix of the path, following symlinks, then clean the not-yet-existing remainder textually, so neither symlinks nor .. can escape.

## Sources
- sources/repos/kornysietsma__tool-gate-hook.md: src/paths.rs; it replaced a regex exclusion of .. that ignored symlinks (unmeasured)

## History
- 2026-11-18 b136: created from the tool-gate-hook repo study
