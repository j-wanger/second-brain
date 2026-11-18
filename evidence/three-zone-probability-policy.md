---
name: Read a judge's probability in three zones, the middle as unsure
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Act on a judge model's probability in three zones: at least 0.8 is yes, at most 0.2 is no, and the middle is unsure, which falls to the default behaviour.

## Sources
- notes/items/gh-qybaihe-mu.md: src/policy.ts

## History
- 2026-11-16 b38: created from mu
- 2026-11-18 b151: Sources line from the mu repo study; statement unchanged
- 2026-11-18 f-b151: verifier b151 (log 20163): the gh-qybaihe-mu note line already cites src/policy.ts for this three-zone policy; qybaihe__mu line removed; statement unchanged
