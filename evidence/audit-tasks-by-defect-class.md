---
name: Audit each benchmark task against four defect classes
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Check each task for four defects: tests that enforce implementation details the prompt never states, prompts that omit requirements the hidden tests check, low-coverage tests that let incomplete fixes pass, and misleading prompts.

## Sources
- notes/items/openai-com-index-separating-signal-from-noise-coding-evaluations.md: OpenAI's SWE-bench Pro audit, via secondary summaries, unverified against the primary post

## History
- 2026-11-16 b25: created from OpenAI's SWE-bench Pro audit note
