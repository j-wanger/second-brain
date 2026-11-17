---
name: Report every review finding with severity and confidence; filter later
kind: technique
attached_to:
  - {to: coverage-then-selection, as: technique}
---
In code review, tell the agent to report every issue without filtering for importance or confidence while finding, attaching severity and confidence to each, so filtering happens in a separate downstream step.

## Sources
- notes/items/gh-trailofbits-claude-code-config.md: claude-md-template.md (unmeasured)

## History
- 2026-11-17 b73: created from the Trail of Bits Claude Code config study
