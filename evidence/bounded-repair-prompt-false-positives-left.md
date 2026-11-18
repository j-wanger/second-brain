---
name: "A bounded repair prompt that tells the agent to leave false positives alone"
kind: technique
attached_to:
  - {to: assemble-one-shot-prompt-by-part, as: technique}
---
Hand scanner findings to a repair agent grouped by file, at most 12 files and 6 findings each, errors first, with 3 lines of code around each; require the smallest change, and have suspected false positives left alone and reported.

## Sources
- sources/repos/scanaislop__aislop.md: aislop src/agents/prompt.ts; unmeasured

## History
- 2026-11-18 b154: created from the aislop repo study
