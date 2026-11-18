---
name: Compress history in three zones
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Keep the first 2 messages frozen, the most recent complete rounds verbatim, and summarize older rounds; start compression in the background at 0.60 of the token limit and run it synchronously at 0.80.

## Sources
- sources/repos/alibaba__open-code-review.md: llmloop/compression.go; MAX_TOKENS 200000

## History
- 2026-11-17 b112: created from the open-code-review repo study
