---
name: Run evolved code under a host audit hook it cannot remove
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
While evolved tool code runs, a host-installed audit hook raises on file, process, socket and environment events, and a profile hook blocks calls into fixed host infrastructure modules.

## Sources
- sources/repos/THU-Agent__continual-harness-evolution.md: host_guard.py in the seed agent; active only inside the guarded candidate call; unmeasured

## History
- 2026-11-17 b106: created from the continual-harness-evolution repo
