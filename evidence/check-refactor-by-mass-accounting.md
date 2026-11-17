---
name: Check a claimed refactor by where the complexity went
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
After a refactor of the heaviest function, check that high-complexity mass fell by that target's own mass; flag a shortfall over 10% as complexity moved elsewhere rather than removed.

## Sources
- notes/items/gh-godagoo-slopcheck-deslop.md: campaign.ts cleanup loop; unmeasured

## History
- 2026-11-16 b60: created from slopcheck-deslop
