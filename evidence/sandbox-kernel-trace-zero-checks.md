---
name: Stream sandbox-kernel trace points out and ledger zero counts
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
Stream structured trace points for every open, exec and connect from the sandbox's kernel to a monitor outside the sandbox, and record deterministic checks per run, such as files opened outside the workspace = 0 and connect attempts = 0.

## Sources
- notes/items/gh-google-gvisor.md: gVisor's seccheck streams trace points as protobufs to an outside process; the per-run checks are the note's proposal, not run; needs a Linux 5.6+ host

## History
- 2026-11-17 b77: created from gVisor
