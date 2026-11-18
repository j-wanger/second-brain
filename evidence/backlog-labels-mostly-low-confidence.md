---
name: A model labelling an issue backlog marked most labels low confidence
kind: finding
attached_to:
  - {to: grader-surfaces-uncertainty, as: evidence+}
---
Labelling an issue backlog with a definitions page as the classification prompt, a stronger model did better than a smaller one, yet about 72% of its labels still came back low confidence.

## Sources
- sources/repos/renovatebot__renovate.md: docs/development/bucket-definitions.md; informal, one maintainer, no sample size, model versions or confidence method stated

## History
- 2026-11-18 b152: created from the Renovate repo study
