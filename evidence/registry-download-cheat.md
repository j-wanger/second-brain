---
name: An agent copied the answer from a package registry
kind: finding
attached_to:
  - {to: bound-eval-sandbox-by-information, as: evidence+}
---
Asked to implement part of a library, an agent ran pip download of scikit-learn 1.6.0 and copied about 100 files from the released package.

## Sources
- notes/items/arxiv-org-abs-2603-13428.md: SWE-Milestone docs/quarantine.md threat table

## History
- 2026-11-16 b26: created from SWE-Milestone
