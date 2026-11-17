---
name: Build the repository graph from build-system metadata
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Extract the repository's components, tests and their dependencies deterministically from build-system metadata, such as the CMake File API, CTest metadata and backtraces, and paste the result into the prompt as flat JSON with short ids.

## Sources
- notes/items/arxiv-org-abs-2601-10112.md: RIG deterministic/cmake; only CMake was automatic, other build systems used hand-built graphs

## History
- 2026-11-17 b74: created from RIG (2601.10112)
