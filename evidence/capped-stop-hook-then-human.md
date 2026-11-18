---
name: Send the agent back from stop a capped number of times, then show the human
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
At stop, diff against the session baseline and send the agent back with each rule's coaching hint, up to a set number of blocks, then show the human the findings once. Switching the checker off is itself flagged.

## Sources
- notes/items/gh-tranhuuhuy297-narc.md: narc internal/hook checkStop, giveUp and the narc-config-weakened rule
- sources/repos/tranhuuhuy297__narc.md: internal/hook/hook.go and config.go: max_blocks defaults to 3, then the human is warned and those findings stop for the session

## History
- 2026-11-17 b75: created from narc
- 2026-11-18 b160: Sources line from the narc repo study; statement unchanged
