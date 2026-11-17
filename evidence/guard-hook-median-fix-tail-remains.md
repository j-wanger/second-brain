---
name: A guard hook's median latency fell while its tail stayed open
kind: finding
attached_to:
  - {to: report-the-tail-beside-the-median, as: evidence+}
---
Removing repeated analysis cut a guard hook's fresh-process median for a 300-line heredoc from 108.3 to 65.4 ms; the motivating history showed about 1.0-second p95 and 2.2-second p99, and tail limits remain.

## Sources
- sources/repos/Dicklesworthstone__destructive_command_guard.md: docs/performance-issue-555.md; first stage only; one loaded host, not a controlled attribution

## History
- 2026-11-17 b91: created from the destructive_command_guard repository
