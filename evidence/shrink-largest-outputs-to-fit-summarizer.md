---
name: Shrink the largest tool outputs until the summarization call fits
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
Before a compaction summary, middle-truncate the largest tool outputs and replace media with a text placeholder until the input fits, so the summarization call itself does not overflow the context window.

## Sources
- sources/repos/UKGovernmentBEIS__inspect_ai.md: src/inspect_ai/model/_compaction/summary.py; unmeasured

## History
- 2026-11-17 b107: created from the Inspect repo study
