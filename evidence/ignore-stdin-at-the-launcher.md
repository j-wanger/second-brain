---
name: "Give no-input child processes stdin 'ignore' at the shared launcher"
kind: technique
attached_to:
  - {to: fix-the-class-at-a-shared-point, as: technique}
---
Spawn no-input children from the shared runner or launcher with stdin 'ignore'; for a child that needs input, supply it, then close its pipe. Check what descendants read: one agent CLI reads piped stdin until end of input.

## Sources
- notes/items/gh-nodejs-node-issues-56537.md: an agent CLI reads piped stdin until end of input with no timeout (verified in its source); no harness hang recorded
- notes/items/gh-nodejs-node-issues-56537.md: the reporter's fix named in the thread: do not inherit stdin into the children

## History
- 2026-11-16 b63: created from Node issue 56537
- 2026-11-17 f-b63: test-runner Sources line replaced (verifier b63, log 9780): it described a project's own runner; now cites the issue's own workaround (do not inherit stdin into the children); the runner fact stays in the project's applies line
- 2026-11-27 improving-the-harness closeout: statement and display name revised per improving-the-harness/1 (sources/owner/2026-11-27-walkthrough-improving-the-harness-1-improvement-triggers.md; review/improving-the-harness-1-idea-rewordings-2026-11-27.md); Atlas recording at the improving-the-harness theme closeout.
