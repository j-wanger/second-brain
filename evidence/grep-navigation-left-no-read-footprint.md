---
name: Search-only navigation left no file-read footprint for task admission
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
In a five-repository preflight, pair yield ranged 0.429 to 0.857; 29 of 30 excluded candidates lacked a file-read footprint, mostly because the agent navigated with search alone, which shows a query but not the file opened.

## Sources
- sources/repos/sjarmak__codeprobe.md: docs/evaluations/r0-seed1-preflight-2026-07-29.md; two models with Bash disallowed; requiring one source-file Read then gave 70 identical task pairs at K=3

## History
- 2026-11-18 b155: created from the codeprobe repo study
