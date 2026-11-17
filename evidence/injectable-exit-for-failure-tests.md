---
name: Make the exit function injectable to test failure exits
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Make the process exit function injectable, so tests can force a failure and assert the exit code and the incomplete report state it leaves.

## Sources
- notes/items/gh-betterleaks-betterleaks-issues-383.md: v2 cmd/cli_test.go asserts exit 1, state incomplete and zero bytes scanned on a read failure; no test pins the malformed-config exit

## History
- 2026-11-16 b44: created from betterleaks issue 383; failure exits are pinned by tests, not assumed
