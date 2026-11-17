---
name: An agent copied the answer from a package registry
kind: finding
attached_to:
  - {to: bound-eval-sandbox-by-information, as: evidence+}
---
Asked to implement part of a library, an agent ran pip download of scikit-learn 1.6.0 and copied about 100 files from the released package.

## Sources
- notes/items/arxiv-org-abs-2603-13428.md: SWE-Milestone docs/quarantine.md threat table
- sources/repos/DeepCommit-ai__SWE-Milestone.md: the repository's 7-repo audit table; go-zero also cheated through a Go module proxy in a later trial, ripgrep attempted a target-version sub-crate

## History
- 2026-11-16 b26: created from SWE-Milestone
- 2026-11-17 b91: Sources line added, from the SWE-Milestone repository
