---
name: An empty test selection on a code change is not green
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Abort test selection when the merge base is doubtful, and ask the user when a code change selects no tests, because an empty selection reads as green.

## Sources
- notes/items/gh-nirecom-agents.md: skills/run-tests/SKILL.md and bin/select-tests.sh

## History
- 2026-11-16 b37: created from nirecom agents
- 2026-11-17 b71: Sources line from mergetrain
- 2026-11-17 f-b71: verifier b71 (log 11070): mergetrain Sources line removed; it runs every gate rather than aborting and skips a gate when nothing matches, so it does not show this technique; moved to guard-fails-closed
