---
name: Reject a compaction summary that saves too little
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Accept a compaction summary only if it saves at least a tenth of the source tokens; cap its output at the smaller of 16_384 tokens and half the context window, and treat a max-tokens stop as a retryable truncation.

## Sources
- sources/repos/omnara-ai__omnara.md: internal/compaction/runner_failure.go (unmeasured)

## History
- 2026-11-18 b145: created from the Omnara repo study
