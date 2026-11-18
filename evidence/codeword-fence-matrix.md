---
name: Test memory read fences with planted codewords
kind: technique
attached_to:
  - {to: agent-reads-with-askers-access, as: technique}
---
Test a memory store's read fences by planting one unique codeword per kind of record and calling every read tool as a remote caller; query by the codeword's middle words so a reply echoing the query is not a hit.

## Sources
- sources/repos/garrytan__g-harness-evals.md: docs/attack/fence-matrix.md

## History
- 2026-11-17 b126: created from the g-harness-evals repo study
