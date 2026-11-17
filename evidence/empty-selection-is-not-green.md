---
name: An empty test selection on a code change is not green
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Abort test selection when the merge base is doubtful, and ask the user when a code change selects no tests, because an empty selection reads as green.

## Sources
- notes/items/gh-nirecom-agents.md: skills/run-tests/SKILL.md and bin/select-tests.sh
- notes/items/gh-yongjip-mergetrain.md: mergetrain skips a path-scoped gate only when the diff from the captured base succeeds and no path matches; a failed diff or unknown base runs every gate

## History
- 2026-11-16 b37: created from nirecom agents
- 2026-11-17 b71: Sources line from mergetrain
