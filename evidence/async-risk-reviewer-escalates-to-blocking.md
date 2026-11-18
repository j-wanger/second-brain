---
name: An asynchronous risk reviewer escalates later actions to blocking review
kind: technique
attached_to:
  - {to: content-keeps-its-trust-tier, as: technique}
  - {to: guard-fails-closed, as: technique}
---
Run a non-blocking model security reviewer over agent actions; a high risk score puts later actions under blocking review. Only user and developer messages and instruction files establish authorization, and truncation markers count as omitted, not benign.

## Sources
- sources/repos/openai__codex.md: codex-rs/prompts/templates/guardian/classifier_instructions.md; action arguments are never shortened to fit the reviewer's budget (unmeasured)

## History
- 2026-11-18 b146: created from the OpenAI Codex repo study
