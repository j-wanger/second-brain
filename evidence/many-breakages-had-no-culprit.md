---
name: Many test breakages had no culprit commit
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
Across 13,600 breakages, about 40% of breakages and about two thirds of unique suspect ranges had no culprit: the failure was a flake.

## Sources
- notes/items/hackthology-com-flake-aware-culprit-finding-html.md: Sec. V, Google's CI

## History
- 2026-11-16 b39: created from the flake-aware culprit finding paper
