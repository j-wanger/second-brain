---
name: A failed dedup keeps the original findings
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
In a whole-repository scan, batch files (by language, 50 per batch) and merge near-duplicate findings with a model call once a batch has at least 4; on any failure keep the batch's original findings unchanged.

## Sources
- sources/repos/alibaba__open-code-review.md: scan/agent.go and scan_template.json; dedup is a best-effort optimisation, never a correctness gate

## History
- 2026-11-17 b112: created from the open-code-review repo study
