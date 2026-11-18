---
name: "The agent file holds only how to build and run, never status"
kind: technique
attached_to:
  - {to: hand-notes-hold-what-rarely-changes, as: technique}
---
Keep the agent's instruction file to how to build and run, updated when a command took several tries; never put status reports in it.

## Sources
- notes/items/ghuntley-com-ralph.md: Ralph loop AGENT.md rule
- sources/repos/ast-grep__ast-grep.md: the agent instruction file gives each build and test command's duration, says never to cancel them, and sets timeouts above those durations; unmeasured

## History
- 2026-11-16 b62: created, from Huntley's Ralph post
- 2026-11-17 b115: Sources line from the ast-grep repo study; statement unchanged
