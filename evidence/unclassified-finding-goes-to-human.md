---
name: A finding with no action defaults to asking the human
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Give each review finding an action (auto-fix, ask-user or no-op); a finding with no action defaults to ask-user, so an unclassified finding fails closed to a human.

## Sources
- notes/items/gh-kunchenguid-no-mistakes.md: no-mistakes internal/types/findings.go
- sources/repos/kunchenguid__no-mistakes.md: internal/types/findings.go ActionOrDefault; covers legacy, IPC- and user-supplied findings on non-schema paths (unmeasured)

## History
- 2026-11-16 b62: created, from the no-mistakes repo
- 2026-11-18 b136: Sources line added from the no-mistakes repo study
