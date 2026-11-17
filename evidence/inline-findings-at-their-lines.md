---
name: Mark each static-analysis finding in the code at its line
kind: technique
attached_to:
  - {to: give-the-located-target, as: technique}
---
Insert each chosen finding into the code at its line as a description plus start and end issue tags around the offending code, and put any failing test's error in the next prompt.

## Sources
- notes/items/arxiv-org-abs-2508-14419.md: section III-C1 prompt format

## History
- 2026-11-16 b50: created from the static-analysis feedback loop paper
