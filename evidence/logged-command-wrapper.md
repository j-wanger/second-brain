---
name: Reach the product only through a wrapper that logs every command
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
The agent reaches the system under test only through one wrapper that reads a root-owned target pin and logs every command with its exit code, so the command record is a by-product, not a later scan.

## Sources
- notes/items/gh-zlab-princeton-sweeper-bench.md: SWEeper-Bench /workspace/task-shell; the design doc says logs are not tamper-proof

## History
- 2026-11-16 b24: created from SWEeper-Bench
