---
name: Call a repeated failure a break, and hold back too-few-to-tell
aliases: [break versus flake rule, consistent failure]
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Four or more failures in a row on one builder, or a commit more than a quarter of builders failed, is a break, not a flake. Hold back one to three newest failures as too few to tell.

## Sources
- notes/items/go-dev-wiki-watchflakes.md: Go's watchflakes; a build also reports at most 3 failures and one new issue, since many failures mean it is probably broken

## History
- 2026-11-16 b8: created from Go's watchflakes
