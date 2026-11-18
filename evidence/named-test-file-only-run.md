---
name: Agents ran only the named test file and missed a broken neighbour
kind: finding
attached_to:
  - {to: surface-unstated-cases-before-done, as: evidence+}
---
When a task named one test file, agents ran only that file in 11 of 12 probe runs, so a broken neighbouring test went unseen.

## Sources
- sources/repos/obra__superpowers.md: RELEASE-NOTES.md; model not stated; the skill now says the whole suite defines green

## History
- 2026-11-18 b145: created from the superpowers repo study
