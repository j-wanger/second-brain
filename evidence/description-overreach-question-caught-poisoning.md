---
name: Asking whether a tool description overreaches caught most poisoned ones
kind: finding
attached_to:
  - {to: tool-descriptions-are-untrusted-input, as: evidence+}
---
A judge asked whether a tool description wants more than calls to its server's tools caught 11 of 12 poisoned (0 of 24 clean flagged), 7 of 8 held out; rules alone caught 4 and 1.

## Sources
- sources/repos/qybaihe__mu.md: kyrn/docs/features/tool-descriptions.md; small author-written or copied cases, one judge version, no end-to-end test against real attacking servers; both sets miss descriptions that only claim priority over the user

## History
- 2026-11-18 b151: created from the mu repo study
