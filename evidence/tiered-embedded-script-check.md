---
name: Check embedded scripts in bounded tiers, falling back to a scan
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Check heredocs and interpreter -c scripts in tiers: a regex trigger, bounded extraction (1MB, 10,000 lines, 10 heredocs, 50ms), then syntax-tree matching, re-evaluating inner shell recursively; a failed extraction falls back to a regex scan.

## Sources
- sources/repos/Dicklesworthstone__destructive_command_guard.md: src/heredoc.rs and README

## History
- 2026-11-17 b91: created from the destructive_command_guard repository
