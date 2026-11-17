---
name: Compact only closed older history and label the summary as context
kind: technique
attached_to:
  - {to: content-keeps-its-trust-tier, as: technique}
---
Compact above 0.9 of the window minus the output allowance. Summarize only closed history before the latest real user turn, keep instructions and the tail verbatim, and label the summary as context, not new instructions.

## Sources
- sources/repos/BerriAI__litellm.md: complexity_router/context_compaction.py and config.py

## History
- 2026-11-17 b89: created from the litellm repo note
