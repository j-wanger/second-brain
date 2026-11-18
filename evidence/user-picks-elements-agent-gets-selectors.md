---
name: Let the user click page elements and hand the agent their selectors
kind: technique
attached_to:
  - {to: give-the-located-target, as: technique}
---
When the user means specific elements on a live page, open a picker where they click them, and return to the agent each element's CSS selector and parent chain, with its text cut to 200 characters and HTML to 500.

## Sources
- sources/repos/badlogic__pi-skills.md: browser-tools browser-pick.js and SKILL.md; unmeasured

## History
- 2026-11-17 b115: created from the pi-skills repo study
