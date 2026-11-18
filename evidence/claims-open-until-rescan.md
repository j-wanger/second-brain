---
name: "Count self-claimed fixes as open until a rescan"
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Count an issue the agent marks fixed or false positive as still open until an independent rescan confirms it. Waiving an issue then widens a lenient-strict score gap instead of raising the score.

## Sources
- notes/items/gh-peteromallet-desloppify.md: verified_strict score mode; not run

## History
- 2026-11-16 b69: created from Desloppify
- 2026-11-18 b149: Sources line from the Desloppify repo study
- 2026-11-18 f-b149: verifier b149 (log 19894): the b69 Desloppify note already cites the verified_strict mode; the earlier note on the same repository already holds this on the item, so one repository was cited twice; peteromallet__desloppify line removed; statement unchanged
