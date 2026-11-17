---
name: Never cut the file list; mark each cut patch with where to read the rest
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
Fit a diff into a reviewer's prompt by keeping a manifest of every changed file uncut, capping each patch (8000 characters) and all patches (100000), cutting on line boundaries, and annotating each cut with where to read the rest.

## Sources
- sources/repos/OpenHands__extensions.md: the PR-review plugin; later files over the total get a header-only stub; unmeasured

## History
- 2026-11-17 b101: created from the OpenHands extensions repo
- 2026-11-17 f-b101: moved from summary-hides-the-gap to tool-output-states-its-limits (verifier b101, log 14537): the technique makes truncated reviewer input state its own cuts
