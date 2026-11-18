---
name: Separate exit codes for act-now, timeout and usage error
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Give a waiting tool distinct exit codes: settled, a terminal state that needs action now (failed, moved, blocked, closed), a timeout or operational failure, and a usage error, so a caller never confuses broken with done.

## Sources
- notes/items/gh-prime-radiant-inc-shepherd-pr.md: exits 0, 3, 1 and 2 in pr-settle.py
- notes/items/gh-betterleaks-betterleaks-issues-347.md: a secret scanner exits 1 for both findings and tool errors; the proposal is 0 clean, 2 findings, 1 error, documented and tested
- sources/repos/umputun__revdiff.md: an opt-in flag makes the review tool exit 10 when annotations were produced, 0 with none and 1 on error, so an agent tells feedback from failure

## History
- 2026-11-16 b38: created from shepherd-pr
- 2026-11-16 b45: Sources line from the gitleaks issue 2129 study
- 2026-11-16 b44: Sources line added from betterleaks issue 347
- 2026-11-16 m-b43: History blocks from two lanes joined after the union merge; the other lane's line moved back up to its section
- 2026-11-16 f-b45: gitleaks 2129 Sources line removed (verifier b45, log 6597): a scanner with one shared code is a counter-instance, not support for the four-code technique; now an avoid line on guard-fails-closed
- 2026-11-18 b161: Sources line from the revdiff repo note
