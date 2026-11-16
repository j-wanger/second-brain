---
name: Check each culprit or flake verdict with deterministic reruns
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
A flake verdict needs a passing rerun at the failing version; a culprit verdict needs the culprit failing and its predecessor passing. Run each check x = ceil(log(1-C)/log f) times, with f floored at 0.1.

## Sources
- notes/items/hackthology-com-flake-aware-culprit-finding-html.md: Sec. IV verifier

## History
- 2026-11-16 b39: created from the flake-aware culprit finding paper
