---
name: When the skip list cannot be trusted, skip nothing
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
A test-skipping client runs every test when the skip-list request errors or its reply fails a strict schema check: an empty skip list is the default, and a throw means run everything.

## Sources
- notes/items/gh-datadog-dd-trace-js.md: onReceivedSkippableSuites and a hand-written response schema check; read, not run

## History
- 2026-11-16 b36: created from dd-trace-js
