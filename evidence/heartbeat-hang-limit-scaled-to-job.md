---
name: Call a job hung from a hook heartbeat, with a limit scaled to the job
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
A hook after each tool call appends to an activity log, a heartbeat independent of the model; a job counts as hung when neither it nor the progress file grew for max(2 × expected minutes, 20).

## Sources
- notes/items/gh-mariomagdy-foreman.md: foreman's mailbox and launcher scripts (read in code; unmeasured)

## History
- 2026-11-16 b46: created from foreman
- 2026-11-17 b99: Sources line from the foreman repo study
- 2026-11-17 f-b99: foreman repo-study Sources line removed (verifier b99, log 14341): it supports neither the hook heartbeat nor the scaled limit, only a file-growth check; the same repository is already cited here through its note; statement unchanged
