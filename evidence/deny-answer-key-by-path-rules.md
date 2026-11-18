---
name: Deny the eval's answer key by path rules
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
When the agent under test runs in the real repository, compile path deny rules over the eval's answer key into the agent's permissions. File-tool denies miss arbitrary subprocess reads, which need an OS sandbox read deny.

## Sources
- sources/repos/fullsend-ai__agent-eval-harness.md: agent_eval/tools/permissions.py

## History
- 2026-11-17 b126: created from the agent-eval-harness repo study
