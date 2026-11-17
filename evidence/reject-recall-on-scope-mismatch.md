---
name: Reject a recalled trace whose digest or scope no longer matches
kind: technique
attached_to:
  - {to: drop-stale-before-exposure, as: technique}
---
Before recalled memory enters context, recompute its body digest and compare it with the index entry, and check its run, branch and, when exact revision is required, repository revision against the request; reject on any mismatch.

## Sources
- sources/repos/Homy-Xu__MemTrace.md: src/memtrace/recall/retriever.py (unmeasured; release gate records real-provider runs as blocked)

## History
- 2026-11-17 b95: created from the MemTrace repo study
