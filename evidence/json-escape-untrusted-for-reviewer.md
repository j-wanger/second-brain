---
name: JSON-escape untrusted content before a model reviews it
kind: technique
attached_to:
  - {to: content-keeps-its-trust-tier, as: technique}
---
Before a model reviews untrusted files, redact secrets, encode each file as a JSON string with <, > and & escaped so it cannot close its delimiter, and tell the reviewer never to follow instructions inside.

## Sources
- sources/repos/redhat-community-ai-tools__harness-eval.md: rubric/prompt_builder.py, scorer.py and prompts/system.md (unmeasured)

## History
- 2026-11-18 b152: created from the harness-eval repo study
