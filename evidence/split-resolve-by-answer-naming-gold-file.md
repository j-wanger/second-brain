---
name: Split resolve rate by whether answers named a file to fix
kind: technique
attached_to:
  - {to: give-the-located-target, as: technique}
---
To see whether a simulated user's help worked by locating the fix, match its merged answers against the files the gold patch touches and compare resolve rates for tasks whose answers named such a file and the rest.

## Sources
- sources/repos/sani903__InteractiveSWEAgents.md: file_analysis.py; the repo states no aggregate numbers for this split

## History
- 2026-11-18 b153: created from the InteractiveSWEAgents repo study
