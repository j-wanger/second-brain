---
name: Judge consent only from the person's own captured prompt
kind: technique
attached_to:
  - {to: content-keeps-its-trust-tier, as: technique}
---
Judge user consent only from the person's own prompt captured at the prompt-submit hook; agent messages, file contents, command output and instruction files never count, and the session transcript, which the agent can rewrite, is never consulted.

## Sources
- sources/repos/FailproofAI__failproofai.md: intent.ts and policies.ts; a stricter variant requiring proof a human typed the prompt recorded nothing on any shipping harness, since no harness sends such a field

## History
- 2026-11-17 b93: created from the failproofai repo study
