---
name: Send the agent back from stop a capped number of times, then show the human
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
At stop, diff against the session baseline and send the agent back with each rule's coaching hint, up to a set number of blocks, then show the human the findings once. Switching the checker off is itself flagged.

## Sources
- notes/items/gh-tranhuuhuy297-narc.md: narc internal/hook checkStop, giveUp and the narc-config-weakened rule

## History
- 2026-11-17 b75: created from narc
- 2026-11-18 b160: Sources line from the narc repo study; statement unchanged
- 2026-11-18 f-b160: verifier b160 (log 21356): sources/repos/tranhuuhuy297__narc.md line removed: notes/items/gh-tranhuuhuy297-narc.md already cites the same checkStop and giveUp; a second study of one repository is not a second source; statement unchanged
