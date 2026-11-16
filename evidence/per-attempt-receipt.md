---
name: Write a receipt per attempt; a missing field makes it ineligible
kind: technique
attached_to:
  - {to: preregister-runs-keep-failures, as: technique}
---
Write a receipt for every attempt: exit status, termination reason, times, deadline and cancel state, output validity, input completeness and the model the CLI reported. A missing field makes the attempt ineligible, so later-found bugs can be scoped.

## Sources
- notes/items/arxiv-org-abs-2610-10961.md: Appendix A.B; the note judges the full receipt with source hashes as machinery that grows its own bug tail (unmeasured)

## History
- 2026-11-16 b34: created from the cross-provider review fault-injection study
