---
name: "Drop runs whose transcript shows a known shortcut action"
kind: technique
attached_to:
  - {to: preregister-runs-keep-failures, as: technique}
---
Before using successful runs, scan each transcript for a known shortcut action, such as running git pull to fetch the fix, and drop runs that used it as reward hacking.

## Sources
- notes/items/gh-gair-nlp-openswe.md: OpenSWE drops trajectories that ran git pull during difficulty curation (paper 3.10)

## History
- 2026-11-16 b28: created, from OpenSWE's banned-action filter
