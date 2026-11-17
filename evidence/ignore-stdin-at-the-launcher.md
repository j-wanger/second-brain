---
name: Give child processes stdin 'ignore' at the shared launcher
kind: technique
attached_to:
  - {to: fix-the-class-at-a-shared-point, as: technique}
---
Spawn each child from the shared runner or launcher with stdin 'ignore', or write and close the pipe, so every grandchild inherits a non-pipe; an agent CLI that reads piped stdin to end of input otherwise hangs on any OS.

## Sources
- notes/items/gh-nodejs-node-issues-56537.md: an agent CLI reads piped stdin until end of input with no timeout (verified in its source); no harness hang recorded
- notes/items/gh-nodejs-node-issues-56537.md: the reporter's fix named in the thread: do not inherit stdin into the children

## History
- 2026-11-16 b63: created from Node issue 56537
- 2026-11-17 f-b63: test-runner Sources line replaced (verifier b63, log 9780): it described a project's own runner; now cites the issue's own workaround (do not inherit stdin into the children); the runner fact stays in the project's applies line
