---
name: Probe subagent isolation with a parent-only marker in captured requests
kind: technique
attached_to:
  - {to: check-a-setting-by-its-effect, as: technique}
---
Plant a unique marker in the parent's prompt only, capture the provider requests, and assert the marker reached the parent but no child request, the child got a new session id, and the child saw only the allowed tools.

## Sources
- sources/repos/google__elephant-goldfish-model.md: tests/integration/opencode_native_probe.py; children must see exactly read and glob; unmeasured

## History
- 2026-11-17 b129: created from the Elephant-Goldfish repo study
