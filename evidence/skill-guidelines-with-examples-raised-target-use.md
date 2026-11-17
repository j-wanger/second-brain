---
name: A skill rewritten as guidelines with bad and good examples changed agent code
kind: finding
attached_to:
  - {to: match-instruction-form-to-failure, as: evidence+}
---
Rewriting a skill from a feature list into 27 guidelines, each with bad and good examples, raised enum use on a chess task from 0 to 9 of 10 Codex runs and cut worst-function complexity from 32-55 to 22-35.

## Sources
- sources/repos/BoundaryML__baml.md: 4 tasks x 4 treatments x 10 runs, one model; metrics are proxies agents may have hill-climbed; one task barely moved

## History
- 2026-11-17 b90: created from the BAML repo
