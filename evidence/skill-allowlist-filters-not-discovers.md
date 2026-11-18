---
name: A skills allowlist filtered skills but did not discover them
kind: finding
attached_to:
  - {to: check-a-setting-by-its-effect, as: evidence+}
---
A skills allowlist only filtered skills the CLI had already discovered: sub-worktree skills were found only when that folder was passed as an added directory, with the allowlist set to all or to the skill's name, never without it.

## Sources
- sources/repos/cyrusagents__cyrus.md: CYPACK-1261 test drive; one SDK probe and a single-repo live session whose model turn failed to log in

## History
- 2026-11-17 b121: created from the Cyrus repo study
