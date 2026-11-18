---
name: A heuristic relabels a result but never suppresses it
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
When a probe's flag may be an artifact, such as a withheld hunk that only touches comments, imports, docstrings or deletions, report it as ungraded cleanup rather than dropping it; sample hunks round-robin across files so reruns agree.

## Sources
- sources/repos/bugyal__skeptic.md: internal/patch/patch.go; unmeasured

## History
- 2026-11-17 b117: created from the skeptic repo study
