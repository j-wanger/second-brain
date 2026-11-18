---
name: Group files into sub-agents from metadata alone
kind: technique
attached_to:
  - {to: fan-out-only-for-separable-work, as: technique}
---
Before review, one model call sees only file metadata (path, status, line counts, no diff) and groups related files; each group, at most 10 files, goes to its own sub-agent. A failed grouping falls back to one file per group.

## Sources
- sources/repos/alibaba__open-code-review.md: agent/grouping.go and the architecture doc; grouping is a best-effort optimisation, never a correctness gate

## History
- 2026-11-17 b112: created from the open-code-review repo study
