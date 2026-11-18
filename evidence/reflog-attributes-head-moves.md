---
name: Judge the agent only on its own changes, read from the reflog
kind: technique
attached_to:
  - {to: checks-judged-by-action, as: technique}
---
Keep a session baseline and classify each move of HEAD from the reflog: commits, amends, reverts, rebase steps and resets that drop commits are the agent's; any other move imports the findings of the range it moved over.

## Sources
- sources/repos/tranhuuhuy297__narc.md: internal/hook/history.go; unclassifiable moves are treated as imported (unmeasured)

## History
- 2026-11-18 b160: created from the narc repo study
- 2026-11-18 f-b160: verifier b160 (log 21357): re-attached from enforce-advice-at-action-points to checks-judged-by-action, beside introduced-only-rules-reasoned-waivers: the technique decides which findings count against the agent so imported commits raise no false accusations, the precision and attribution concern of that idea
