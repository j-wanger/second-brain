---
name: The agent under test reads only; the harness applies its full-file replacements
kind: technique
attached_to:
  - {to: durable-writes-run-by-the-harness, as: technique}
---
Run every agent under test with read-only tools or a read-only sandbox and have it return full-file replacement JSON, modified and new files, no diffs. The harness applies the files, so all agents share one output contract.

## Sources
- sources/repos/ucr-riple__NITR.md: submit/backends/claude_cli.py, codex_cli.py and opencode_cli.py; a before-and-after hash snapshot rejects any workspace change; read, not run

## History
- 2026-11-18 b161: created from the NITR repo note
