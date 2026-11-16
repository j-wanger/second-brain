---
name: Delete a test only when another dominates it on owner and failure domain
kind: technique
attached_to:
  - {to: selective-repair, as: technique}
---
Test A dominates test B only when both guard the same owner, branch, result and failure domain and A's oracle is at least as independent; keep the strongest test per failure domain and compare counts and skips before and after.

## Sources
- notes/items/gh-mrzoyo-deslop-gpt.md: references/test-smells.md and SKILL.md; coverage, test count and test-created config never count as an owner; one hermetic cross-layer test per delivery path is kept

## History
- 2026-11-16 b37: created from deslop
