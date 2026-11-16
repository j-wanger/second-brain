---
name: Keep a bounded excerpt beside the pointer to raw output
kind: technique
attached_to:
  - {to: bound-durable-records, as: technique}
---
A committed process record holds a bounded head-and-tail excerpt plus a pointer (CI run id, artifact path), never raw tool or CI output. Keep the excerpt beside the pointer, because CI logs expire.

## Sources
- notes/items/gh-openai-codex-issues-24948.md: proposed rule for review records in a repository; unmeasured

## History
- 2026-11-16 b38: created from the Codex session-log growth issue
