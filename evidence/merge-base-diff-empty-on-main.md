---
name: A merge-base diff was empty on main, so main ran no tests and read green
kind: finding
attached_to:
  - {to: guard-fails-closed, as: evidence+}
---
Change-based test selection diffed against the merge base; on a push to main the merge base equals HEAD, so the diff was empty, main ran no tests and reported green until a fix 1 h 44 min later.

## Sources
- notes/items/gh-zed-industries-zed-pull-26551.md: Zed PR 26613 fixed it by comparing with HEAD~1 when there is no base ref

## History
- 2026-11-16 b64: created from the Zed CI refactor pull request study
