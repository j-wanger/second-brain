---
name: A gate on editor tools missed most first changes
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence-}
---
In a 39-cell suite, guidance gated on editor tools came before 3 of 24 first changes, shell markers 9, every request 24, but also injected guidance on 15 actions with no change. Public traces show shell writes markers miss.

## Sources
- notes/items/arxiv-org-abs-2610-35992.md: controlled boundary suite; public traces lack per-step filesystem state. In the live study guidance preceded every observed first change, but only 15 of 76 arms changed a file and all via the editor tool, so no shell-first write was tested live

## History
- 2026-11-16 b19: created from the guidance-timing audit
- 2026-11-16 f-b19: evidence+ changed to evidence- (verifier b19, log 2226: an action point defined by tool name misses changes made through other routes, a way the idea's implementation fails; the source does not claim guidance improves repairs)
