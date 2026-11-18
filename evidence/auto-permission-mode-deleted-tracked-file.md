---
name: An auto permission mode let a meant-to-be-read-only agent delete a tracked file
kind: finding
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: evidence+}
  - {to: check-a-setting-by-its-effect, as: evidence+}
---
One agent CLI's auto permission mode, used for an agent meant to be read-only, was observed allowing a shell redirect write and an rm -f that deleted a tracked file.

## Sources
- sources/repos/umputun__revmux.md: .claude/rules/executor.md; one observation, no count; a redirect is shell syntax, so a command denylist cannot block it

## History
- 2026-11-18 f-b161: created (verifier b161, missed item on revmux item 11, two verifier lines): an observed write-through the resolver kept only as unmeasured design rationale
