---
name: Merge stderr into stdout inside the container to keep marker order
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Wrap the test command so stderr merges into stdout inside the container, keeping marker-delimited results in order, instead of reassembling two pipes on the host, where they have no ordering guarantee.

## Sources
- sources/repos/bugyal__skeptic.md: internal/docker/docker.go

## History
- 2026-11-17 b117: created from the skeptic repo study
