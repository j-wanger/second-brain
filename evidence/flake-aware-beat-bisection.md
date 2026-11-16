---
name: Flake-aware culprit finding beat bisection, mostly on flaky ranges
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
Every flake-aware variant beat every bisection variant on accuracy (p < 1e-12), but with a real culprit the gap was small, Bisect(1) about 96.1% against about 97.5%; most of the win came on flaky ranges.

## Sources
- notes/items/hackthology-com-flake-aware-culprit-finding-html.md: Sec. V, 13,600 breakages

## History
- 2026-11-16 b39: created from the flake-aware culprit finding paper
