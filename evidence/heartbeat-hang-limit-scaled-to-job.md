---
name: Call a job hung from a hook heartbeat, with a limit scaled to the job
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
A hook after each tool call appends to an activity log, a heartbeat independent of the model; a job counts as hung when neither it nor the progress file grew for max(2 × expected minutes, 20).

## Sources
- notes/items/gh-mariomagdy-foreman.md: foreman's mailbox and launcher scripts (read in code; unmeasured)
- sources/repos/MarioMagdy__foreman.md: repo study of mailbox.py; a hang check exits 1 when neither PROGRESS.md nor ACTIVITY.log grew for N minutes (the scaling rule is not in this note; unmeasured)

## History
- 2026-11-16 b46: created from foreman
- 2026-11-17 b99: Sources line from the foreman repo study
